import json
import re
import time
from collections import Counter
from pathlib import Path

import polib
from deep_translator import GoogleTranslator


ROOT = Path(r"D:\Codex\laboratory_management\i18n")
LANGS = {
    "zh_CN.po": "zh-CN",
    "th_TH.po": "th",
}

MASK_PATTERNS = [
    re.compile(r"<code>.*?</code>"),
    re.compile(r"</?[^>]+>"),
    re.compile(r"%\([^)]+\)[a-zA-Z]"),
    re.compile(r"%[sdif]"),
    re.compile(r"\{[^{}]+\}"),
]

SKIP_EXACT = {
    "AA",
    "AE",
    "AR",
    "GET",
    "POST",
    "POST JSON",
}

SKIP_REGEXES = [
    re.compile(r"^\d{2,}[sx]$"),
    re.compile(r"^\d+x$"),
]

MANUAL_OVERRIDES = {
    "zh-CN": {
        "%(years)s years %(months)s months %(days)s days": "%(years)s年 %(months)s个月 %(days)s天",
        "Enable 'Allow Referral Testing' before setting a default referral lab.": "请先启用“允许委外检测”，再设置默认委外实验室。",
        "Total samples: %(total)s, reported: %(reported)s, overdue: %(overdue)s": "标本总数：%(total)s，已报告：%(reported)s，已逾期：%(overdue)s",
        "'Clinical Report - %s' % (object.name)": "'临床报告 - %s' % (object.name)",
        "'Compact Report - %s' % (object.name)": "'简版报告 - %s' % (object.name)",
        "'Custody Investigation - %s' % (object.name)": "'监管调查 - %s' % (object.name)",
        "'Custody Manifest - %s' % (object.name)": "'监管清单 - %s' % (object.name)",
        "'Lab Report - %s' % (object.name)": "'检验报告 - %s' % (object.name)",
        "'Label - %s' % (object.name)": "'标签 - %s' % (object.name)",
        "'Pathology Report - %s' % (object.name)": "'病理报告 - %s' % (object.name)",
        "New": "新建",
        "Request": "申请",
        "Requester": "申请人",
        "Create Request": "创建申请",
        "Create Test Request": "创建检验申请",
        "All Requests": "全部申请",
        "Accession": "收样",
        "Accession / Barcode": "收样 / 条码",
        "Accession Barcode": "收样条码",
        "Accession No.": "收样号",
        "Accessioned": "已收样",
        "Collection": "采样",
        "Collection Date": "采样日期",
        "Collected": "已采样",
        "Dispatch": "发送",
        "Dispatch Count": "发送数量",
        "Dispatch Logs": "发送日志",
        "Closed By": "关闭人",
        "Closure Note": "关闭说明",
        "Estimated Report": "预计报告时间",
        "<strong>Request:</strong>": "<strong>申请：</strong>",
        "<strong>Requester:</strong>": "<strong>申请人：</strong>",
        "<strong>Accession:</strong>": "<strong>收样：</strong>",
        "<strong>Accession</strong>": "<strong>收样</strong>",
        "<strong>Collection Date:</strong>": "<strong>采样日期：</strong>",
        "<strong>Collection:</strong>": "<strong>采样：</strong>",
        "<strong>Dispatch State:</strong>": "<strong>发送状态：</strong>",
        "<strong>Dispatch Time</strong>": "<strong>发送时间</strong>",
        "<strong>Dispatch:</strong>": "<strong>发送：</strong>",
        "<strong>Closed By</strong>": "<strong>关闭人</strong>",
        "<strong>Closure Note:</strong>": "<strong>关闭说明：</strong>",
        "<strong>Estimated Report:</strong>": "<strong>预计报告时间：</strong>",
        "\n<div class=\"o_lab_cc_flow\">\n  <div style=\"display:flex;flex-wrap:wrap;gap:10px;align-items:center;\">\n    <div class=\"badge rounded-pill text-bg-secondary\">1) Request</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">2) Sample</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">3) Analysis</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">4) Review</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">5) Report</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">6) Dispatch / Portal</div>\n  </div>\n  <p style=\"margin-top:8px;\">Use the buttons below to jump to each queue directly. This page is the recommended single entry point for daily operations.</p>\n</div>\n": "\n<div class=\"o_lab_cc_flow\">\n  <div style=\"display:flex;flex-wrap:wrap;gap:10px;align-items:center;\">\n    <div class=\"badge rounded-pill text-bg-secondary\">1) 申请</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">2) 标本</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">3) 检测</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">4) 审核</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">5) 报告</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">6) 发送 / Portal</div>\n  </div>\n  <p style=\"margin-top:8px;\">使用下方按钮可直接跳转到各个队列。此页面是日常操作建议使用的统一入口。</p>\n</div>\n",
        "\n<ul>\n  <li><b>Reception</b>: Create request, verify patient/specimen data, start triage/quote.</li>\n  <li><b>Analyst</b>: Receive sample, start analysis, complete result entry and mark done.</li>\n  <li><b>Reviewer</b>: Process manual review, technical/medical review, and release report.</li>\n  <li><b>Quality</b>: Monitor QC rejects, overdue samples, and open tasks for risk control.</li>\n</ul>\n": "\n<ul>\n  <li><b>接待</b>：创建申请，核对患者/标本数据，并开始分诊/报价。</li>\n  <li><b>检验员</b>：接收标本，开始检测，完成结果录入并标记完成。</li>\n  <li><b>审核员</b>：处理人工复核、技术/医学审核，并发布报告。</li>\n  <li><b>质量</b>：监控 QC 拒收、超期标本和开放任务，执行风险控制。</li>\n</ul>\n",
        "Use placeholders like {{control_id}}, {{patient_name}}, {{service_code}}, {{result_value}}": "使用 {{control_id}}、{{patient_name}}、{{service_code}}、{{result_value}} 等占位符",
        "{\"field_map\":{\"accession\":\"OBR.3\"}}": "{\"field_map\":{\"accession\":\"OBR.3\"}}",
        "{\"priority\":\"stat\"}": "{\"priority\":\"stat\"}",
        "{portal_history_url}": "{portal_history_url}",
        "{portal_sample_url}": "{portal_sample_url}",
        "CSV Columns: accession, instrument_code, test_code, result, remark(optional)": "CSV 列：收样号、instrument_code、test_code、结果、备注（可选）",
        "CSV Columns: accession, service_code, result, remark(optional)": "CSV 列：收样号、service_code、结果、备注（可选）",
        "CSV columns required: accession, instrument_code, test_code, result, remark(optional).": "需要 CSV 列：收样号、instrument_code、test_code、结果、备注（可选）。",
        "CSV columns required: accession, service_code, result, remark(optional).": "需要 CSV 列：收样号、service_code、结果、备注（可选）。",
        "Inbound result payload requires accession.": "入站结果载荷必须包含收样号。",
        "Laboratory Sample (Accession)": "实验室样本（收样号）",
        "Missing accession or service_code": "缺少收样号或 service_code",
        "Missing accession, instrument_code, or test_code": "缺少收样号、instrument_code 或 test_code",
        "One accession/accession barcode per line. System assigns in current empty-well order.": "每行一个收样号/收样条码。系统会按当前空孔顺序分配。",
        "Paste barcode/accession codes, one per line": "粘贴条码/收样号，每行一个",
        "Please input accession/barcode.": "请输入收样号/条码。",
        "Please paste at least one accession/barcode line.": "请至少粘贴一行收样号/条码。",
        "Request %(name)s is approved. Please create sample accession.": "申请 %(name)s 已获批准。请创建样本收样号。",
        "Sample not found for accession %s.": "未找到收样号为 %s 的样本。",
        "Sample received at accessioning desk": "样本已在收样台接收",
        "Samples / Accessions": "样本 / 收样号",
        "Scan barcode or input accession...": "扫描条码或输入收样号...",
        "Control Dashboard": "控制中心",
        "Monitor requests, active samples, released reports and open billing items.": "监控申请、在检标本、已发布报告和未结账单项目。",
        "Open Requests": "查看申请",
        "Browse Reports": "查看报告",
        "All requests": "全部申请",
        "All reports": "全部报告",
        "All invoices": "全部发票",
        "Bulk Import": "批量导入",
        "Laboratory Portal": "实验室门户",
        "Laboratory Report": "检验报告",
        "Published Report": "已发布报告",
        "Request Lifecycle": "申请流程",
        "Basic Information": "基本信息",
        "Specimens and Tests": "标本与检验项目",
        "Forms and Attachments": "表单与附件",
        "Submit": "提交",
        "<span class=\"lab-badge lab-badge--success\">Reported</span>": "<span class=\"lab-badge lab-badge--success\">已出报告</span>",
    },
    "th": {
        "%(years)s years %(months)s months %(days)s days": "%(years)s ปี %(months)s เดือน %(days)s วัน",
        "Enable 'Allow Referral Testing' before setting a default referral lab.": "โปรดเปิดใช้งาน 'Allow Referral Testing' ก่อนตั้งค่าห้องปฏิบัติการส่งตรวจภายนอกเริ่มต้น",
        "Total samples: %(total)s, reported: %(reported)s, overdue: %(overdue)s": "ตัวอย่างทั้งหมด: %(total)s, ออกรายงานแล้ว: %(reported)s, เกินกำหนด: %(overdue)s",
        "'Clinical Report - %s' % (object.name)": "'รายงานทางคลินิก - %s' % (object.name)",
        "'Compact Report - %s' % (object.name)": "'รายงานแบบย่อ - %s' % (object.name)",
        "'Custody Investigation - %s' % (object.name)": "'การสอบสวนการควบคุมดูแล - %s' % (object.name)",
        "'Custody Manifest - %s' % (object.name)": "'บัญชีรายการการควบคุมดูแล - %s' % (object.name)",
        "'Lab Report - %s' % (object.name)": "'รายงานห้องปฏิบัติการ - %s' % (object.name)",
        "'Label - %s' % (object.name)": "'ฉลาก - %s' % (object.name)",
        "'Pathology Report - %s' % (object.name)": "'รายงานพยาธิวิทยา - %s' % (object.name)",
        "New": "ใหม่",
        "Request": "คำขอ",
        "Requester": "ผู้ยื่นคำขอ",
        "Create Request": "สร้างคำขอ",
        "Create Test Request": "สร้างคำขอตรวจ",
        "All Requests": "คำขอทั้งหมด",
        "Accession": "รับตัวอย่าง",
        "Accession / Barcode": "รับตัวอย่าง / บาร์โค้ด",
        "Accession Barcode": "บาร์โค้ดรับตัวอย่าง",
        "Accession No.": "เลขรับตัวอย่าง",
        "Accessioned": "รับตัวอย่างแล้ว",
        "Collection": "การเก็บสิ่งส่งตรวจ",
        "Collection Date": "วันที่เก็บสิ่งส่งตรวจ",
        "Collected": "เก็บสิ่งส่งตรวจแล้ว",
        "Dispatch": "การส่ง",
        "Dispatch Count": "จำนวนการส่ง",
        "Dispatch Logs": "บันทึกการส่ง",
        "Closed By": "ปิดโดย",
        "Closure Note": "หมายเหตุการปิด",
        "Estimated Report": "เวลารายงานโดยประมาณ",
        "<strong>Request:</strong>": "<strong>คำขอ:</strong>",
        "<strong>Requester:</strong>": "<strong>ผู้ยื่นคำขอ:</strong>",
        "<strong>Accession:</strong>": "<strong>รับตัวอย่าง:</strong>",
        "<strong>Accession</strong>": "<strong>รับตัวอย่าง</strong>",
        "<strong>Collection Date:</strong>": "<strong>วันที่เก็บสิ่งส่งตรวจ:</strong>",
        "<strong>Collection:</strong>": "<strong>การเก็บสิ่งส่งตรวจ:</strong>",
        "<strong>Dispatch State:</strong>": "<strong>สถานะการส่ง:</strong>",
        "<strong>Dispatch Time</strong>": "<strong>เวลาที่ส่ง</strong>",
        "<strong>Dispatch:</strong>": "<strong>การส่ง:</strong>",
        "<strong>Closed By</strong>": "<strong>ปิดโดย</strong>",
        "<strong>Closure Note:</strong>": "<strong>หมายเหตุการปิด:</strong>",
        "<strong>Estimated Report:</strong>": "<strong>เวลารายงานโดยประมาณ:</strong>",
        "\n<div class=\"o_lab_cc_flow\">\n  <div style=\"display:flex;flex-wrap:wrap;gap:10px;align-items:center;\">\n    <div class=\"badge rounded-pill text-bg-secondary\">1) Request</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">2) Sample</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">3) Analysis</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">4) Review</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">5) Report</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">6) Dispatch / Portal</div>\n  </div>\n  <p style=\"margin-top:8px;\">Use the buttons below to jump to each queue directly. This page is the recommended single entry point for daily operations.</p>\n</div>\n": "\n<div class=\"o_lab_cc_flow\">\n  <div style=\"display:flex;flex-wrap:wrap;gap:10px;align-items:center;\">\n    <div class=\"badge rounded-pill text-bg-secondary\">1) คำขอ</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">2) ตัวอย่าง</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">3) การวิเคราะห์</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">4) การทบทวน</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">5) รายงาน</div>\n    <div>→</div>\n    <div class=\"badge rounded-pill text-bg-secondary\">6) การส่ง / พอร์ทัล</div>\n  </div>\n  <p style=\"margin-top:8px;\">ใช้ปุ่มด้านล่างเพื่อไปยังแต่ละคิวได้โดยตรง หน้านี้เป็นจุดเข้าใช้งานหลักที่แนะนำสำหรับงานประจำวัน</p>\n</div>\n",
        "\n<ul>\n  <li><b>Reception</b>: Create request, verify patient/specimen data, start triage/quote.</li>\n  <li><b>Analyst</b>: Receive sample, start analysis, complete result entry and mark done.</li>\n  <li><b>Reviewer</b>: Process manual review, technical/medical review, and release report.</li>\n  <li><b>Quality</b>: Monitor QC rejects, overdue samples, and open tasks for risk control.</li>\n</ul>\n": "\n<ul>\n  <li><b>จุดรับงาน</b>: สร้างคำขอ ตรวจสอบข้อมูลผู้ป่วย/สิ่งส่งตรวจ และเริ่มคัดกรอง/ออกใบเสนอราคา</li>\n  <li><b>นักวิเคราะห์</b>: รับตัวอย่าง เริ่มการวิเคราะห์ บันทึกผลให้เสร็จ และทำเครื่องหมายว่าเสร็จสิ้น</li>\n  <li><b>ผู้ทบทวน</b>: ดำเนินการทบทวนด้วยตนเอง การทบทวนทางเทคนิค/ทางการแพทย์ และออกรายงาน</li>\n  <li><b>ฝ่ายคุณภาพ</b>: ติดตามการปฏิเสธ QC ตัวอย่างที่เกินกำหนด และงานเปิดเพื่อควบคุมความเสี่ยง</li>\n</ul>\n",
        "%(msg)s\nRetry window exceeded (deadline: %(deadline)s).": "%(msg)s\nเลยช่วงเวลาที่อนุญาตให้ลองใหม่แล้ว (กำหนดเวลา: %(deadline)s)",
        "<select class=\"form-select\" name=\"submit_mode\">\n                                <option value=\"quote\">Create Quotation</option>\n                                <option value=\"confirm\">Confirm Order Now</option>\n                                <option value=\"cart\">Add To Cart</option>\n                            </select>": "<select class=\"form-select\" name=\"submit_mode\">\n                                <option value=\"quote\">สร้างใบเสนอราคา</option>\n                                <option value=\"confirm\">ยืนยันคำสั่งซื้อทันที</option>\n                                <option value=\"cart\">เพิ่มลงรถเข็น</option>\n                            </select>",
        "<select name=\"channel\" class=\"form-select\">\n                                        <option value=\"bank\">Bank Transfer</option>\n                                        <option value=\"cash\">Cash</option>\n                                        <option value=\"card\">Card</option>\n                                        <option value=\"wallet\">Wallet</option>\n                                        <option value=\"other\">Other</option>\n                                    </select>": "<select name=\"channel\" class=\"form-select\">\n                                        <option value=\"bank\">โอนเงินผ่านธนาคาร</option>\n                                        <option value=\"cash\">เงินสด</option>\n                                        <option value=\"card\">บัตร</option>\n                                        <option value=\"wallet\">กระเป๋าเงิน</option>\n                                        <option value=\"other\">อื่น ๆ</option>\n                                    </select>",
        "Use placeholders like {{control_id}}, {{patient_name}}, {{service_code}}, {{result_value}}": "ใช้ตัวแปรแทนค่า เช่น {{control_id}}, {{patient_name}}, {{service_code}}, {{result_value}}",
        "{\"field_map\":{\"accession\":\"OBR.3\"}}": "{\"field_map\":{\"accession\":\"OBR.3\"}}",
        "{\"priority\":\"stat\"}": "{\"priority\":\"stat\"}",
        "{portal_history_url}": "{portal_history_url}",
        "{portal_sample_url}": "{portal_sample_url}",
        "CSV Columns: accession, instrument_code, test_code, result, remark(optional)": "คอลัมน์ CSV: เลขรับตัวอย่าง, instrument_code, test_code, ผลลัพธ์, หมายเหตุ (ไม่บังคับ)",
        "CSV Columns: accession, service_code, result, remark(optional)": "คอลัมน์ CSV: เลขรับตัวอย่าง, service_code, ผลลัพธ์, หมายเหตุ (ไม่บังคับ)",
        "CSV columns required: accession, instrument_code, test_code, result, remark(optional).": "ต้องมีคอลัมน์ CSV: เลขรับตัวอย่าง, instrument_code, test_code, ผลลัพธ์, หมายเหตุ (ไม่บังคับ)",
        "CSV columns required: accession, service_code, result, remark(optional).": "ต้องมีคอลัมน์ CSV: เลขรับตัวอย่าง, service_code, ผลลัพธ์, หมายเหตุ (ไม่บังคับ)",
        "Inbound result payload requires accession.": "เพย์โหลดผลลัพธ์ขาเข้าต้องมีเลขรับตัวอย่าง",
        "Laboratory Sample (Accession)": "ตัวอย่างห้องปฏิบัติการ (เลขรับตัวอย่าง)",
        "Missing accession or service_code": "ไม่มีเลขรับตัวอย่างหรือ service_code",
        "Missing accession, instrument_code, or test_code": "ไม่มีเลขรับตัวอย่าง, instrument_code หรือ test_code",
        "One accession/accession barcode per line. System assigns in current empty-well order.": "หนึ่งเลขรับตัวอย่าง/บาร์โค้ดรับตัวอย่างต่อหนึ่งบรรทัด ระบบจะจัดวางตามลำดับหลุมว่างปัจจุบัน",
        "Paste barcode/accession codes, one per line": "วางบาร์โค้ด/เลขรับตัวอย่าง หนึ่งรายการต่อบรรทัด",
        "Please input accession/barcode.": "กรุณากรอกเลขรับตัวอย่าง/บาร์โค้ด",
        "Please paste at least one accession/barcode line.": "โปรดวางอย่างน้อยหนึ่งบรรทัดของเลขรับตัวอย่าง/บาร์โค้ด",
        "Request %(name)s is approved. Please create sample accession.": "คำขอ %(name)s ได้รับการอนุมัติแล้ว กรุณาสร้างเลขรับตัวอย่าง",
        "Sample not found for accession %s.": "ไม่พบตัวอย่างสำหรับเลขรับตัวอย่าง %s",
        "Sample received at accessioning desk": "รับตัวอย่างที่จุดรับตัวอย่างแล้ว",
        "Samples / Accessions": "ตัวอย่าง / เลขรับตัวอย่าง",
        "Scan barcode or input accession...": "สแกนบาร์โค้ดหรือกรอกเลขรับตัวอย่าง...",
        "Control Dashboard": "แดชบอร์ดควบคุม",
        "Monitor requests, active samples, released reports and open billing items.": "ติดตามคำขอ ตัวอย่างที่กำลังดำเนินการ รายงานที่ออกแล้ว และรายการวางบิลที่ยังเปิดอยู่",
        "Open Requests": "เปิดรายการคำขอ",
        "Browse Reports": "ดูรายงาน",
        "All requests": "คำขอทั้งหมด",
        "All reports": "รายงานทั้งหมด",
        "All invoices": "ใบแจ้งหนี้ทั้งหมด",
        "Bulk Import": "นำเข้าจำนวนมาก",
        "Laboratory Portal": "พอร์ทัลห้องปฏิบัติการ",
        "Laboratory Report": "รายงานห้องปฏิบัติการ",
        "Published Report": "รายงานที่เผยแพร่แล้ว",
        "Request Lifecycle": "วงจรคำขอ",
        "Basic Information": "ข้อมูลพื้นฐาน",
        "Specimens and Tests": "สิ่งส่งตรวจและการทดสอบ",
        "Forms and Attachments": "แบบฟอร์มและไฟล์แนบ",
        "Submit": "ส่ง",
        "<span class=\"lab-badge lab-badge--success\">Reported</span>": "<span class=\"lab-badge lab-badge--success\">ออกรายงานแล้ว</span>",
    },
}


def needs_translation(entry):
    if entry.obsolete:
        return False
    if entry.msgid == "":
        return False
    if entry.msgstr and entry.msgstr != entry.msgid:
        return False
    if entry.msgstr_plural:
        for k, v in entry.msgstr_plural.items():
            if v and v != entry.msgid_plural:
                return False
    return True


def should_skip_text(text):
    stripped = (text or "").strip()
    if not stripped:
        return True
    if stripped in SKIP_EXACT:
        return True
    for pattern in SKIP_REGEXES:
        if pattern.fullmatch(stripped):
            return True
    if stripped.startswith("/"):
        return True
    if re.fullmatch(r"[A-Z0-9_.:/<>=&;()\-+\s]+", stripped):
        return True
    if not re.search(r"[A-Za-z]", stripped):
        return True
    return False


def mask_text(text):
    tokens = {}
    masked = text
    token_index = 0
    for pattern in MASK_PATTERNS:
        while True:
            match = pattern.search(masked)
            if not match:
                break
            token = f"[[[{token_index}]]]"
            token_index += 1
            tokens[token] = match.group(0)
            masked = masked[: match.start()] + token + masked[match.end() :]
    return masked, tokens


def unmask_text(text, tokens):
    result = text
    for token, value in tokens.items():
        result = result.replace(token, value)
    return result


def translate_literal(text, translator):
    if should_skip_text(text):
        return text
    expr_match = re.match(r"^'(.+)' % \((.+)\)$", text)
    if expr_match:
        translated_inner = translate_text(expr_match.group(1), translator)
        return f"'{translated_inner}' % ({expr_match.group(2)})"
    masked, tokens = mask_text(text)
    translated = translator.translate(masked)
    if translated is None:
        return text
    return unmask_text(translated, tokens)


def translate_text(text, translator):
    try:
        return translate_literal(text, translator)
    except Exception:
        time.sleep(1.0)
        try:
            return translate_literal(text, translator)
        except Exception:
            return text


def save_progress(po, po_path, cache, cache_path):
    po.save(str(po_path))
    cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")


def process_po(po_path, target_lang, limit=None):
    po = polib.pofile(str(po_path))
    translator = GoogleTranslator(source="en", target=target_lang)
    cache_path = po_path.with_suffix(po_path.suffix + f".{target_lang}.cache.json")
    if cache_path.exists():
        cache = json.loads(cache_path.read_text(encoding="utf-8"))
    else:
        cache = {}

    overrides = MANUAL_OVERRIDES.get(target_lang, {})
    backup_path = po_path.with_suffix(po_path.suffix + ".bak")
    if not backup_path.exists():
        backup_path.write_text(po_path.read_text(encoding="utf-8"), encoding="utf-8")

    changed = 0
    reasons = Counter()
    since_last_save = 0
    for entry in po:
        if not needs_translation(entry):
            continue
        if limit is not None and changed >= limit:
            break
        if entry.msgid_plural:
            singular_key = f"sg::{entry.msgid}"
            plural_key = f"pl::{entry.msgid_plural}"
            if entry.msgid in overrides:
                cache[singular_key] = overrides[entry.msgid]
                reasons["override_plural_sg"] += 1
            elif singular_key not in cache:
                cache[singular_key] = translate_text(entry.msgid, translator)
                time.sleep(0.15)
                reasons["machine_plural_sg"] += 1
            if entry.msgid_plural in overrides:
                cache[plural_key] = overrides[entry.msgid_plural]
                reasons["override_plural_pl"] += 1
            elif plural_key not in cache:
                cache[plural_key] = translate_text(entry.msgid_plural, translator)
                time.sleep(0.15)
                reasons["machine_plural_pl"] += 1
            entry.msgstr_plural["0"] = cache[singular_key]
            entry.msgstr_plural["1"] = cache[plural_key]
            changed += 1
            since_last_save += 1
            if changed % 100 == 0:
                print(f"{po_path.name}: translated {changed} entries")
            if since_last_save >= 50:
                save_progress(po, po_path, cache, cache_path)
                since_last_save = 0
            continue

        key = entry.msgid
        if key in overrides:
            cache[key] = overrides[key]
            reasons["override"] += 1
        elif key not in cache:
            cache[key] = translate_text(entry.msgid, translator)
            time.sleep(0.15)
            reasons["machine"] += 1
        entry.msgstr = cache[key]
        changed += 1
        since_last_save += 1
        if changed % 100 == 0:
            print(f"{po_path.name}: translated {changed} entries")
        if since_last_save >= 50:
            save_progress(po, po_path, cache, cache_path)
            since_last_save = 0

    save_progress(po, po_path, cache, cache_path)
    print(f"{po_path.name} summary:", dict(reasons))
    return changed


def main():
    for file_name, target_lang in LANGS.items():
        po_path = ROOT / file_name
        changed = process_po(po_path, target_lang)
        print(file_name, changed)


if __name__ == "__main__":
    main()
