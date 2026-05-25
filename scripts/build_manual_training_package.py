from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(r"D:\Codex\laboratory_management")
SCREEN_DIR = ROOT / "artifacts" / "manual_training_screens_2026-03-24"
OUT_DIR = ROOT / "artifacts" / "manual_training_refresh_20260324"
PAYLOAD_PATH = OUT_DIR / "codex_manual_training_payload_detailed.json"
ASSET_PATH = OUT_DIR / "codex_manual_training_assets.json"

ARTICLE_ROOT_NAME = "Laboratory Management System Manual (EN/ZH/TH)"
USER_MANUAL_ROOT_NAME = "User Manual"
COURSE_NAME = "iMyTest Laboratory Management System Full Training (EN/ZH/TH)"

IMAGE_FILES = {
    "__IMG_CONTROL_CENTER__": {"file": "control_center.png", "title": "Manual Screenshot - Control Center"},
    "__IMG_MENU_OPERATIONS__": {"file": "menu_operations.png", "title": "Manual Screenshot - Operations Menu"},
    "__IMG_MENU_QUALITY__": {"file": "menu_quality.png", "title": "Manual Screenshot - Quality Menu"},
    "__IMG_MENU_CONFIGURATION__": {"file": "menu_configuration.png", "title": "Manual Screenshot - Configuration Menu"},
    "__IMG_REQUEST_TYPE__": {"file": "request_type_form.png", "title": "Manual Screenshot - Request Type"},
    "__IMG_PHYSICIAN__": {"file": "physician_form.png", "title": "Manual Screenshot - Physician Form"},
    "__IMG_DYNAMIC_FORM__": {"file": "dynamic_form_form.png", "title": "Manual Screenshot - Dynamic Form"},
    "__IMG_SERVICE__": {"file": "service_form.png", "title": "Manual Screenshot - Service Form"},
    "__IMG_PANEL__": {"file": "panel_form.png", "title": "Manual Screenshot - Panel Form"},
    "__IMG_REPORT_TEMPLATE__": {"file": "report_template_form.png", "title": "Manual Screenshot - Report Template"},
    "__IMG_REQUEST_FORM__": {"file": "request_form.png", "title": "Manual Screenshot - Request Form"},
    "__IMG_SAMPLE__": {"file": "sample_form.png", "title": "Manual Screenshot - Sample Form"},
    "__IMG_INSTRUMENT_RUN__": {"file": "instrument_run_form.png", "title": "Manual Screenshot - Instrument Run"},
    "__IMG_CHANGE_CONTROL__": {"file": "change_control_form.png", "title": "Manual Screenshot - Change Control"},
    "__IMG_RISK_REGISTER__": {"file": "risk_register_form.png", "title": "Manual Screenshot - Risk Register"},
    "__IMG_CALIBRATION__": {"file": "calibration_form.png", "title": "Manual Screenshot - Calibration"},
    "__IMG_SANITATION_PLAN__": {"file": "sanitation_plan_form.png", "title": "Manual Screenshot - Sanitation Plan"},
    "__IMG_PORTAL_DASHBOARD__": {"file": "portal_dashboard.png", "title": "Manual Screenshot - Portal Dashboard"},
    "__IMG_PORTAL_REQUEST__": {"file": "portal_request_wizard.png", "title": "Manual Screenshot - Portal Request Wizard"},
    "__IMG_PORTAL_REPORT__": {"file": "portal_report_h5.png", "title": "Manual Screenshot - Portal Report H5"},
}


def figure(token: str, en: str, zh: str, th: str) -> str:
    return f"""
<div style="margin:16px 0 24px 0;">
  <img src="{token}" style="width:100%; max-width:1180px; border:1px solid #d8dee6; border-radius:12px; box-shadow:0 6px 16px rgba(0,0,0,0.06);" />
  <div style="font-size:13px; color:#5b6470; margin-top:8px;">
    <div><b>EN:</b> {en}</div>
    <div><b>ZH:</b> {zh}</div>
    <div><b>TH:</b> {th}</div>
  </div>
</div>
"""


def card(title: str, body: str) -> str:
    return f"""
<div style="border:1px solid #d8dee6; border-radius:12px; padding:18px; margin:14px 0; background:#fafbfd;">
  <h3 style="margin:0 0 10px 0;">{title}</h3>
  {body}
</div>
"""


def page(title: str, intro: str, body: str) -> str:
    return f"""
<div style="font-family:Arial, 'Noto Sans Thai', 'Microsoft YaHei', sans-serif; line-height:1.65; color:#1f2937; max-width:1180px; margin:0 auto;">
  <h1 style="font-size:30px; margin:0 0 10px 0;">{title}</h1>
  <p style="font-size:15px; color:#4b5563;">{intro}</p>
  {body}
</div>
"""


def trilingual_page(article_title: str, intro_en: str, intro_zh: str, intro_th: str, body_en: str, body_zh: str, body_th: str) -> str:
    return page(
        article_title,
        f"{intro_en}<br/><br/>{intro_zh}<br/><br/>{intro_th}",
        f"""
<div style="border-top:3px solid #1d4f91; padding-top:18px; margin-top:12px;">
  <h2 style="color:#1d4f91;">EN - English</h2>
  {body_en}
</div>
<div style="border-top:3px solid #2b7a0b; padding-top:18px; margin-top:24px;">
  <h2 style="color:#2b7a0b;">ZH - 中文</h2>
  {body_zh}
</div>
<div style="border-top:3px solid #9a4d00; padding-top:18px; margin-top:24px;">
  <h2 style="color:#9a4d00;">TH - ภาษาไทย</h2>
  {body_th}
</div>
""",
    )


def ul(items: list[str]) -> str:
    return "<ul>" + "".join(f"<li>{item}</li>" for item in items) + "</ul>"


def ol(items: list[str]) -> str:
    return "<ol>" + "".join(f"<li>{item}</li>" for item in items) + "</ol>"


def chapter(title: str, intro_en: str, intro_zh: str, intro_th: str, en_blocks: list[str], zh_blocks: list[str], th_blocks: list[str]) -> dict:
    return {
        "name": title,
        "body": trilingual_page(title, intro_en, intro_zh, intro_th, "".join(en_blocks), "".join(zh_blocks), "".join(th_blocks)),
    }


ARTICLES: list[dict] = []
SLIDE_DEFS: list[tuple[int, str, str, str, str]] = []


ARTICLES.append(chapter(
    ARTICLE_ROOT_NAME,
    "This root article explains how the complete manual and training package should be used.",
    "本总览文章说明整套手册和培训包应如何配合使用。",
    "บทนำนี้อธิบายวิธีใช้คู่มือและชุดการฝึกอบรมทั้งหมดร่วมกัน",
    [
        "<p>This manual is the operating companion for the iMyTest laboratory built on Odoo Enterprise and the Laboratory Management module. It is written for new employees, supervisors, quality staff, and project owners who need to understand not only where to click, but why each configuration exists.</p>",
        figure("__IMG_CONTROL_CENTER__", "Control Center on the live system used as the daily start page for laboratory work.", "实际系统中的控制中心，可作为实验室日常工作的起始页。", "หน้าควบคุมจริงของระบบ ใช้เป็นหน้าเริ่มต้นงานประจำวันของห้องปฏิบัติการ"),
        card("How to use this manual", ol([
            "Read Chapter 1 first to understand the paperless operating philosophy and the role split between Odoo Enterprise modules and the laboratory module.",
            "Follow Chapters 2 to 4 when setting up a new site or a new laboratory company.",
            "Use Chapters 5 to 8 for day-to-day request, sample, testing, review, and institutional work.",
            "Use Chapter 9 whenever you configure integrations, governance, maintenance, calibration, sanitation, or evidence records.",
            "Keep Chapter 10 and the menu reference nearby during go-live and staff onboarding.",
        ])),
        card("System philosophy", ul([
            "Odoo Enterprise carries the management system backbone: Knowledge, Documents, Sign, Approvals, Maintenance, Employees, Certifications, Helpdesk, Project, and Spreadsheet/BI.",
            "The laboratory module carries the professional laboratory workflow: request intake, sample accessioning, testing, review, release, pathology, QC, risk, CAPA, change control, calibration, sanitation, and portal delivery.",
            "ISO 15189 readiness depends on the two parts working together: the laboratory module drives operations, while Enterprise modules hold controlled evidence, approvals, signatures, training, and management oversight.",
        ])),
        figure("__IMG_PORTAL_DASHBOARD__", "Portal dashboard used by patients and institutions to submit or review laboratory work.", "患者或机构在门户端提交与查看检验工作时使用的仪表板。", "แดชบอร์ดพอร์ทัลสำหรับผู้ป่วยและสถาบันในการส่งคำขอและติดตามผลตรวจ"),
    ],
    [
        "<p>本手册是 iMyTest 基于 Odoo Enterprise 与 Laboratory Management 模块搭建的医学实验室系统的正式操作指南。它面向新员工、组长、质量负责人、项目负责人，重点不仅是“在哪里点击”，还包括“为什么要这样配置”和“这项配置在质量体系中起什么作用”。</p>",
        card("建议阅读顺序", ol([
            "先阅读第 1 章，理解无纸化运行理念，以及 Odoo 企业版模块与实验室模块之间的分工。",
            "新建公司、实验室或首次上线时，按第 2 到第 4 章完成基础设置与主数据配置。",
            "日常业务执行时，重点参考第 5 到第 8 章，覆盖申请、样本、检测、审核、报告和机构业务。",
            "涉及接口、治理、维护保养、校准、清洁消毒、证据留存时，请查阅第 9 章。",
            "上线前检查和员工培训时，请同时使用第 10 章和菜单参考章节。",
        ])),
        card("系统总体理念", ul([
            "Odoo Enterprise 负责管理体系底座：知识库、文档、电子签名、审批、维护保养、员工、证书、帮助台、项目、报表分析。",
            "实验室模块负责专业实验室流程：申请、接样、检测、审核、报告、病理、质控、风险、CAPA、变更控制、校准、清洁消毒、Portal 交付。",
            "满足 ISO 15189 的关键不是单一模块，而是“业务流程 + 电子证据 + 审批签核 + 培训追踪 + 管理评审”的闭环。",
        ])),
    ],
    [
        "<p>คู่มือนี้เป็นคู่มือการใช้งานหลักของระบบห้องปฏิบัติการการแพทย์ iMyTest ที่สร้างบน Odoo Enterprise และโมดูล Laboratory Management โดยเขียนสำหรับพนักงานใหม่ หัวหน้างาน ผู้รับผิดชอบคุณภาพ และผู้ดูแลโครงการ เพื่อให้เข้าใจทั้ง “ต้องกดตรงไหน” และ “ทำไมต้องตั้งค่าแบบนี้” รวมถึงผลต่อระบบคุณภาพ</p>",
        card("ลำดับการอ่านที่แนะนำ", ol([
            "เริ่มจากบทที่ 1 เพื่อเข้าใจแนวคิดการทำงานแบบไร้กระดาษ และบทบาทของ Odoo Enterprise เทียบกับโมดูลห้องปฏิบัติการ",
            "ถ้ากำลังตั้งค่าบริษัทใหม่ ห้องปฏิบัติการใหม่ หรือเริ่มใช้งานครั้งแรก ให้อ่านบทที่ 2 ถึง 4 ตามลำดับ",
            "สำหรับงานประจำวัน ให้เน้นบทที่ 5 ถึง 8 ซึ่งครอบคลุมคำขอตรวจ ตัวอย่าง การทดสอบ การทบทวน รายงาน และงานของลูกค้าองค์กร",
            "เมื่อเกี่ยวข้องกับอินทิเกรชัน ธรรมาภิบาล การบำรุงรักษา การสอบเทียบ การทำความสะอาดฆ่าเชื้อ และหลักฐานอิเล็กทรอนิกส์ ให้ดูบทที่ 9",
            "ก่อน go-live หรืออบรมพนักงานใหม่ ให้ใช้บทที่ 10 และบทอ้างอิงเมนูร่วมกัน",
        ])),
        card("แนวคิดหลักของระบบ", ul([
            "Odoo Enterprise รับผิดชอบโครงสร้างระบบคุณภาพ เช่น Knowledge, Documents, Sign, Approvals, Maintenance, Employees, Certifications, Helpdesk, Project และ Spreadsheet/BI",
            "โมดูลห้องปฏิบัติการรับผิดชอบเวิร์กโฟลว์ห้องปฏิบัติการ เช่น คำขอตรวจ รับตัวอย่าง ตรวจวิเคราะห์ ทบทวน รายงาน พยาธิวิทยา QC ความเสี่ยง CAPA การควบคุมการเปลี่ยนแปลง การสอบเทียบ การสุขาภิบาล และพอร์ทัล",
            "การรองรับ ISO 15189 เกิดจากการเชื่อมกันของ “กระบวนการปฏิบัติการ + หลักฐานอิเล็กทรอนิกส์ + การอนุมัติ/ลายเซ็น + การอบรม + การทบทวนโดยฝ่ายบริหาร”",
        ])),
    ],
))

ARTICLES.append(chapter(
    "01 System Overview and Roles",
    "Understand the architecture before touching configuration.",
    "在做任何配置之前，先理解系统结构与角色分工。",
    "ก่อนเริ่มตั้งค่าใด ๆ ให้เข้าใจสถาปัตยกรรมระบบและบทบาทผู้ใช้งานก่อน",
    [
        "<p>The control center is the operational home page for internal users. Staff should not browse random menus to find work. They should open the control center, review the Today First section, then work from the role-focused shortcuts.</p>",
        figure("__IMG_CONTROL_CENTER__", "Control Center with Today First, My Work, Operations, and Governance tabs.", "控制中心页面，包含 Today First、My Work、Operations、Governance 等标签。", "หน้า Control Center ที่มีแท็บ Today First, My Work, Operations และ Governance"),
        card("Role model", ul([
            "<b>Reception / Front Desk</b>: creates and triages requests, confirms clients, doctors, and specimens, and checks pre-authorization before work starts.",
            "<b>Analyst / Bench staff</b>: receives specimens, runs worksheets, enters or imports results, and escalates technical issues.",
            "<b>Reviewer</b>: performs technical and medical review, verifies release blockers, and confirms report readiness.",
            "<b>Quality / Governance staff</b>: manages QC, EQA, risk, CAPA, change control, sanitation, calibration follow-up, and evidence completeness.",
            "<b>Manager</b>: monitors throughput, governance readiness, institutional service scope, contract rules, and go-live discipline.",
        ])),
        card("Why this matters for ISO 15189", ul([
            "Role separation supports traceability and prevents one person from carrying out incompatible steps without oversight.",
            "The system records who performed, reviewed, approved, signed, and released each activity.",
            "Paperless work only succeeds when each role uses the system as the source of truth instead of keeping private spreadsheets or notebook records.",
        ])),
    ],
    [
        "<p>内部用户的起点应该是控制中心，而不是到处打开菜单寻找工作。正确的做法是：先看 Today First，再进入 My Work，最后根据岗位快捷入口进入具体队列。</p>",
        card("岗位分工", ul([
            "<b>前台 / 接样</b>：创建和分流申请，确认客户、医生与标本信息，检查预授权或财务限制。",
            "<b>检测人员</b>：接收标本、执行 worksheet / run、录入或导入结果，并上报技术问题。",
            "<b>审核人员</b>：完成技术审核和医学审核，检查放行阻断项，确认报告是否可发布。",
            "<b>质量 / 治理人员</b>：管理质控、室间质评、风险、CAPA、变更控制、清洁消毒、校准跟踪和证据完整性。",
            "<b>管理者</b>：监控产能、治理状态、机构服务范围、合同规则和上线执行纪律。",
        ])),
        card("为什么这对 ISO 15189 重要", ul([
            "岗位分离有助于形成可追溯链，避免一个人无监督地完成互相冲突的步骤。",
            "系统会记录每一步是谁执行、谁审核、谁批准、谁签署、谁发布。",
            "无纸化成功的前提是：系统成为唯一可信来源，而不是员工私下再保留纸本或个人表格。",
        ])),
    ],
    [
        "<p>สำหรับผู้ใช้ภายใน หน้าควบคุมควรเป็นจุดเริ่มต้นหลัก ไม่ใช่การคลิกเมนูแบบสุ่มเพื่อหางานที่ต้องทำ ขั้นตอนที่ถูกต้องคือ ดู Today First ก่อน จากนั้นดู My Work แล้วจึงเข้าแถวงานตามปุ่มลัดของบทบาทตนเอง</p>",
        card("แบบจำลองบทบาท", ul([
            "<b>แผนกรับสิ่งส่งตรวจ</b>: สร้างและคัดแยกคำขอ ยืนยันลูกค้า แพทย์ และข้อมูลสิ่งส่งตรวจ รวมถึงตรวจสอบ pre-authorization",
            "<b>นักวิเคราะห์ / เจ้าหน้าที่โต๊ะปฏิบัติการ</b>: รับตัวอย่าง จัดการ worksheet / run บันทึกหรือนำเข้าผล และยกระดับปัญหาทางเทคนิค",
            "<b>ผู้ทบทวน</b>: ทำ technical review และ medical review ตรวจ release blockers และยืนยันความพร้อมของรายงาน",
            "<b>เจ้าหน้าที่คุณภาพ / governance</b>: ดูแล QC, EQA, ความเสี่ยง, CAPA, change control, sanitation, การสอบเทียบ และความครบถ้วนของหลักฐาน",
            "<b>ผู้จัดการ</b>: ติดตาม throughput, readiness ด้าน governance, ขอบเขตบริการของลูกค้าองค์กร และวินัยการใช้งานระบบ",
        ])),
        card("เหตุผลด้าน ISO 15189", ul([
            "การแยกบทบาทช่วยให้เส้นทางการตรวจสอบย้อนหลังชัดเจน และลดการทำงานที่ขัดกันโดยไม่มีการกำกับ",
            "ระบบบันทึกว่าใครเป็นผู้ดำเนินการ ผู้ทบทวน ผู้อนุมัติ ผู้ลงนาม และผู้ปล่อยรายงาน",
            "การทำงานแบบไร้กระดาษจะได้ผลเมื่อทุกคนใช้ระบบเป็นแหล่งข้อมูลหลัก ไม่ใช้สมุดหรือสเปรดชีตส่วนตัวเป็นข้อมูลจริง",
        ])),
    ],
))

ARTICLES.append(chapter(
    "02 Preparation and Base Setup",
    "Set the enterprise backbone correctly before configuring catalog or workflow.",
    "在配置目录和流程之前，先把企业版底座配置正确。",
    "ก่อนตั้งค่าแคตตาล็อกหรือเวิร์กโฟลว์ ต้องตั้งโครงสร้างพื้นฐานของ Enterprise ให้ถูกต้องก่อน",
    [
        figure("__IMG_MENU_CONFIGURATION__", "Configuration menu regrouped for catalog, workflow, organization, instruments, and contracts.", "配置菜单已按目录、流程、组织、仪器、合同重新分组。", "เมนู Configuration ถูกจัดกลุ่มใหม่ตามแคตตาล็อก เวิร์กโฟลว์ องค์กร เครื่องมือ และสัญญา"),
        card("Enterprise modules to activate and own", ul([
            "<b>Knowledge</b>: operating manual, role SOP, onboarding guides, and quick references.",
            "<b>Documents</b>: controlled forms, policies, SOP PDFs, external certificates, and retained evidence.",
            "<b>Sign</b>: training acknowledgement, controlled document receipt, and electronic completion sign-off.",
            "<b>Approvals</b>: change control, exceptional release approval, institutional scope approval, and non-standard request approval.",
            "<b>Maintenance</b>: equipment register, preventive maintenance, room cleaning tasks, and repair history.",
            "<b>Employees / Certifications</b>: position, competency, certificate expiry, and training ownership.",
            "<b>Helpdesk / Project</b>: complaints, corrective actions, implementation tasks, and follow-up work packages.",
            "<b>Spreadsheet / BI</b>: KPI dashboards and management review packs.",
        ])),
        card("Base configuration sequence", ol([
            "Confirm company, timezone, languages, and branding first. Use English as the coding language and enable Chinese and Thai translations.",
            "Create internal security groups and assign staff. Do not give broad manager rights to everyone just because the system is new.",
            "Decide who owns QMS content in Knowledge and Documents, and who approves electronic changes.",
            "Create departments, physicians, institution contacts, portal users, and authorization templates before opening request intake.",
            "Install and configure Maintenance because instruments, calibration, sanitation, and equipment-linked workflows depend on it.",
        ])),
    ],
    [
        card("企业版基础模块建议", ul([
            "<b>Knowledge</b>：放操作手册、岗位 SOP、培训说明、快速参考。",
            "<b>Documents</b>：放受控表单、制度、SOP PDF、外部证书和留存证据。",
            "<b>Sign</b>：用于培训签收、受控文件签收、电子完成签核。",
            "<b>Approvals</b>：用于变更控制、特殊放行、机构服务范围审批、非标准申请审批。",
            "<b>Maintenance</b>：用于设备台账、预防性维护、房间清洁任务、维修历史。",
            "<b>Employees / Certifications</b>：用于岗位、能力、证书到期、培训责任归属。",
            "<b>Helpdesk / Project</b>：用于投诉、整改任务、实施项目和跟进工作包。",
            "<b>Spreadsheet / BI</b>：用于 KPI 仪表板和管理评审资料包。",
        ])),
        figure("__IMG_REQUEST_TYPE__", "Request Type form showing how intake rules are controlled.", "Request Type 表单，用于控制申请受理规则。", "ฟอร์ม Request Type สำหรับกำหนดกติกาการรับคำขอตรวจ"),
        card("建议的准备顺序", ol([
            "先确认公司、时区、语言和品牌标识。编码语言保持英文，同时开启中文和泰文。",
            "建立内部权限组并分配员工，不要因为系统刚上线就把过宽权限赋给所有人。",
            "确定谁负责 Knowledge / Documents 的管理，以及谁负责电子审批。",
            "在正式开放申请前，先建立科室、医生、机构联系人、portal 用户和授权模板。",
            "安装并配置 Maintenance，因为仪器、校准、清洁消毒和设备联动流程都会依赖它。",
        ])),
    ],
    [
        card("โมดูล Enterprise ที่ควรเปิดใช้งาน", ul([
            "<b>Knowledge</b>: คู่มือการใช้งาน SOP ตามบทบาท และเอกสาร onboarding",
            "<b>Documents</b>: แบบฟอร์มควบคุม เอกสารนโยบาย SOP PDF ใบรับรองภายนอก และหลักฐานที่ต้องเก็บ",
            "<b>Sign</b>: การรับทราบการอบรม การรับทราบเอกสารควบคุม และการลงนามอิเล็กทรอนิกส์",
            "<b>Approvals</b>: ใช้สำหรับ change control, exceptional release, การอนุมัติขอบเขตบริการ และคำขอที่ไม่เป็นมาตรฐาน",
            "<b>Maintenance</b>: ทะเบียนอุปกรณ์ งานบำรุงรักษาเชิงป้องกัน งานทำความสะอาดพื้นที่ และประวัติการซ่อม",
            "<b>Employees / Certifications</b>: ตำแหน่ง ความสามารถ วันหมดอายุใบรับรอง และผู้รับผิดชอบการอบรม",
            "<b>Helpdesk / Project</b>: ข้อร้องเรียน งานแก้ไข corrective action และงานติดตามโครงการ",
            "<b>Spreadsheet / BI</b>: แดชบอร์ด KPI และชุดเอกสารสำหรับ management review",
        ])),
        card("ลำดับการตั้งค่าพื้นฐาน", ol([
            "ยืนยันบริษัท เขตเวลา ภาษา และภาพลักษณ์ก่อน โดยใช้ภาษาอังกฤษเป็นภาษาโค้ด และเปิดใช้งานภาษาจีนกับภาษาไทย",
            "สร้างกลุ่มสิทธิ์ภายในและกำหนดผู้ใช้ตามบทบาท อย่าให้สิทธิ์ผู้จัดการกว้างเกินจำเป็น",
            "กำหนดผู้ดูแล QMS ใน Knowledge และ Documents รวมถึงผู้อนุมัติการเปลี่ยนแปลงแบบอิเล็กทรอนิกส์",
            "สร้างแผนก แพทย์ ผู้ติดต่อสถาบัน ผู้ใช้พอร์ทัล และ authorization templates ก่อนเริ่มรับคำขอจริง",
            "ติดตั้งและตั้งค่า Maintenance เพราะเครื่องมือ การสอบเทียบ การสุขาภิบาล และเวิร์กโฟลว์ที่ผูกกับอุปกรณ์ขึ้นกับโมดูลนี้",
        ])),
    ],
))

ARTICLES.append(chapter(
    "03 Master Data Configuration",
    "Master data is the quality boundary of the system. Keep it clean, versioned, and reviewed.",
    "主数据就是系统的质量边界，必须干净、受控、可复核。",
    "ข้อมูลหลักคือขอบเขตคุณภาพของระบบ ต้องสะอาด ควบคุมได้ และทบทวนได้",
    [
        figure("__IMG_PHYSICIAN__", "Physician master data with department and contact structure.", "医生主数据包含科室与联系方式结构。", "ข้อมูลหลักแพทย์ที่มีแผนกและโครงสร้างข้อมูลติดต่อ"),
        figure("__IMG_DYNAMIC_FORM__", "Dynamic form used for project-specific questionnaires or consent content.", "动态表单可用于项目特异性问卷或知情同意。", "Dynamic form ใช้สำหรับแบบสอบถามเฉพาะโครงการหรือเอกสารยินยอม"),
        card("What belongs in master data", ul([
            "Request Types: who can submit, what service scope applies, and what operational rule set is active.",
            "Departments and Physicians: who orders the test and how requests are routed or traced.",
            "Patients, institutions, and contact hierarchy: who owns the case and who can view portal content.",
            "Dynamic Forms and consent content: what extra information is mandatory for a given panel or service.",
            "Sanitation types, waste types, calibration types, and other governance master data: keep these configurable and translated.",
        ])),
        card("Practical rules", ol([
            "Do not let staff invent free-text master data during daily work. Create reviewed master records instead.",
            "If a value affects report content, pricing, workflow, or permissions, treat it as controlled master data.",
            "When you retire a master value, inactivate it instead of deleting it, so historic records remain readable.",
            "When a master value changes meaning, create a new record and process it through change control rather than silently editing the old meaning.",
        ])),
    ],
    [
        figure("__IMG_REQUEST_TYPE__", "Request Type is the gatekeeper of personal vs institutional intake and allowed catalog scope.", "Request Type 控制个人/机构申请方式以及允许的目录范围。", "Request Type ใช้ควบคุมคำขอส่วนบุคคล/สถาบันและขอบเขตแคตตาล็อกที่อนุญาต"),
        card("哪些属于主数据", ul([
            "Request Type：决定谁能申请、能看到哪些服务/Panel、适用什么运营规则。",
            "科室与医生：决定谁送检、谁开单、谁在流程中被引用与追踪。",
            "患者、机构和联系人层级：决定病例归属、Portal 可见性和业务对象关系。",
            "动态表单与知情同意内容：决定某个项目是否必须额外采集临床信息。",
            "清洁消毒类型、废弃物类型、校准类型等治理型主数据：必须可配置、可翻译。",
        ])),
        card("实务建议", ol([
            "日常操作不要让工作人员随意输入自由文本主数据，应创建可复核的正式主记录。",
            "凡是会影响报告内容、价格、流程或权限的值，都应按受控主数据处理。",
            "停用主数据时优先失效而不是删除，保证历史记录仍然可读。",
            "如果某个主数据的含义已经发生变化，应新建记录并走变更控制，而不是悄悄改旧值。",
        ])),
    ],
    [
        card("อะไรคือข้อมูลหลัก", ul([
            "Request Types: กำหนดว่าใครส่งคำขอได้ เห็น service/panel ใด และใช้กติกาการทำงานแบบไหน",
            "Departments และ Physicians: กำหนดว่าใครเป็นผู้สั่งตรวจ ผู้ส่งตรวจ และใช้สำหรับติดตามย้อนหลัง",
            "Patients, institutions และลำดับชั้นของผู้ติดต่อ: กำหนดเจ้าของเคสและการมองเห็นบนพอร์ทัล",
            "Dynamic Forms และแบบฟอร์มยินยอม: กำหนดว่าการทดสอบใดต้องเก็บข้อมูลเพิ่มเติม",
            "Sanitation types, waste types, calibration types และข้อมูล governance อื่น ๆ: ควรเป็นข้อมูลหลักที่ตั้งค่าได้และแปลได้",
        ])),
        card("กติกาที่ควรใช้", ol([
            "ไม่ควรให้เจ้าหน้าที่สร้างค่าข้อมูลหลักแบบ free-text ระหว่างงานประจำวัน ควรสร้างเป็น master record ที่ผ่านการทบทวน",
            "ถ้าค่าหนึ่งมีผลต่อรายงาน ราคา เวิร์กโฟลว์ หรือสิทธิ์การเข้าถึง ให้ถือเป็น controlled master data",
            "เมื่อเลิกใช้ค่าหนึ่ง ให้ inactivate แทนการลบ เพื่อให้ข้อมูลย้อนหลังยังอ่านได้",
            "ถ้าความหมายของค่าข้อมูลหลักเปลี่ยนไป ควรสร้าง record ใหม่และใช้ change control แทนการแก้ความหมายเดิมแบบเงียบ ๆ",
        ])),
    ],
))

ARTICLES.append(chapter(
    "04 Test Catalog (Service and Panel)",
    "Build the catalog carefully because request behavior, result structure, automation, and portal display all depend on it.",
    "检测目录是整个系统的核心，申请行为、结果结构、自动化和 Portal 展示都依赖它。",
    "แคตตาล็อกการทดสอบเป็นแกนกลางของระบบ เพราะพฤติกรรมคำขอ โครงสร้างผล การทำงานอัตโนมัติ และการแสดงผลบนพอร์ทัลต่างขึ้นกับส่วนนี้",
    [
        figure("__IMG_SERVICE__", "Analysis Service form with core laboratory definition.", "Analysis Service 表单，定义单项检测的核心属性。", "ฟอร์ม Analysis Service สำหรับกำหนดคุณสมบัติหลักของการทดสอบรายรายการ"),
        figure("__IMG_PANEL__", "Panel form used to bundle services into a sellable and orderable package.", "Panel 表单可将多个 Service 组合成可销售、可申请的套餐。", "ฟอร์ม Panel ใช้รวมหลาย service เป็นแพ็กเกจที่ขายและสั่งตรวจได้"),
        figure("__IMG_REPORT_TEMPLATE__", "Report template form for institution-specific or project-specific report output.", "报告模板表单，用于机构特异性或项目特异性的报告输出。", "ฟอร์ม Report Template สำหรับรายงานเฉพาะสถาบันหรือโครงการ"),
        card("Service design checklist", ul([
            "Define the analytical meaning first: specimen, methodology, units, reference logic, criticality, and whether method validation is required.",
            "Decide whether the service is directly orderable or profile/panel only.",
            "Define result capture style: numeric, qualitative, categorical, interpretation-only, pathology narrative, or instrument import.",
            "Link report behavior, interpretation profile, AI usage, dynamic forms, and portal exposure deliberately.",
        ])),
        card("Panel design checklist", ul([
            "Use a panel for commercial packages or workflow bundles, not to hide badly designed services.",
            "A panel may reuse the same service in multiple commercial combinations. The service remains the technical entity; the panel is the ordering package.",
            "When institutions have different package scope, control it through request type, institution catalog rules, and contract logic instead of cloning identical services.",
        ])),
    ],
    [
        card("Service 设计要点", ul([
            "先定义分析意义：标本类型、方法学、单位、参考范围逻辑、危急值特性，以及是否要求方法学验证。",
            "决定该 service 是否可以单独申请，还是仅用于 panel/profile 内部打包。",
            "确定结果录入方式：数值型、定性型、分类型、解释型、病理描述型或仪器导入型。",
            "明确关联报告模板、解释模板、AI 解读、动态表单和 portal 展示行为。",
        ])),
        card("Panel 设计要点", ul([
            "Panel 用于商业套餐或工作流组合，不应用来掩盖 service 设计不清的问题。",
            "同一个 service 可以出现在多个套餐中。技术上 service 是检测实体，panel 是订购与销售组合。",
            "如果不同机构可见范围不同，应通过 request type、机构目录规则、合同价规则控制，而不是复制一堆相同 service。",
        ])),
    ],
    [
        card("แนวทางออกแบบ Service", ul([
            "กำหนดความหมายทางวิเคราะห์ก่อน ได้แก่ ชนิดสิ่งส่งตรวจ วิธีการ หน่วย ตรรกะค่าอ้างอิง ระดับวิกฤต และการต้องมี method validation หรือไม่",
            "ตัดสินใจว่า service นี้สั่งได้โดยตรงหรือใช้เฉพาะใน panel/profile",
            "กำหนดรูปแบบการรับผล: ตัวเลข, เชิงคุณภาพ, เชิงหมวดหมู่, interpretation-only, พยาธิวิทยาเชิงบรรยาย หรือ import จากเครื่องมือ",
            "เชื่อมโยง report template, interpretation profile, AI, dynamic forms และการแสดงผลบน portal อย่างมีเจตนา",
        ])),
        card("แนวทางออกแบบ Panel", ul([
            "ใช้ panel สำหรับแพ็กเกจเชิงพาณิชย์หรือกลุ่มงาน ไม่ใช่เพื่อซ่อน service ที่ออกแบบไม่ดี",
            "service เดียวกันสามารถใช้ในหลายแพ็กเกจได้ โดย service คือหน่วยทางเทคนิค ส่วน panel คือหน่วยการสั่งและการขาย",
            "ถ้าสถาบันต่างกันมีขอบเขตบริการต่างกัน ให้ควบคุมด้วย request type, institution catalog rules และ contract logic แทนการคัดลอก service ซ้ำ",
        ])),
    ],
))

ARTICLES.append(chapter(
    "05 Request Workflow",
    "This chapter teaches both the internal request desk flow and the portal request flow.",
    "本章同时说明内部接单流程与 Portal 送检流程。",
    "บทนี้อธิบายทั้งการรับคำขอภายในและการส่งคำขอผ่านพอร์ทัล",
    [
        figure("__IMG_PORTAL_REQUEST__", "Portal request wizard used by external clients.", "外部客户在 Portal 端使用的申请向导。", "ตัวช่วยสร้างคำขอบนพอร์ทัลสำหรับลูกค้าภายนอก"),
        figure("__IMG_REQUEST_FORM__", "Back-office request form used by reception and institutional staff.", "后台接样/机构人员使用的申请表单。", "ฟอร์มคำขอในระบบหลังบ้านที่ใช้โดย reception และเจ้าหน้าที่ลูกค้าองค์กร"),
        card("Request workflow logic", ol([
            "Choose the correct request type first. Personal and institutional requests are not the same. Request type controls visibility, allowed catalog, portal behavior, and downstream ownership.",
            "Confirm patient demographics and requester information before selecting tests. In a quality system, wrong identity is more dangerous than slow typing.",
            "Add specimen groups in the same structure the laboratory will receive them. A single request may have multiple specimens and each specimen group may contain multiple ordered services or panels.",
            "Attach documents at request time whenever the request depends on paper forms, referral notes, identity copies, consent, or clinical context.",
            "If the request is incomplete, do not fake completion. Hold or return it with a reason so the audit trail reflects reality.",
        ])),
    ],
    [
        card("申请流程逻辑", ol([
            "第一步先选对 Request Type。个人送检和机构送检不是一回事，Request Type 会影响可见目录、Portal 行为和后续归属。",
            "在选择项目之前，先确认患者身份信息和送检方信息。质量体系里，身份错误比录入慢更危险。",
            "按实验室实际接收到的结构添加标本组合。一个申请可以包含多个标本组，每个标本组又可以包含多个 service 或 panel。",
            "凡是申请依赖纸质单据、转诊单、身份证明、知情同意或临床说明时，应在申请阶段就上传附件。",
            "如果信息不完整，不要为了让流程继续而假装完成，应明确挂起或退回，并记录原因。",
        ])),
    ],
    [
        card("ตรรกะของคำขอ", ol([
            "เริ่มจากเลือก Request Type ให้ถูกต้อง คำขอส่วนบุคคลและคำขอสถาบันไม่เหมือนกัน และจะมีผลต่อแคตตาล็อกที่เห็น พฤติกรรมพอร์ทัล และเจ้าของเคส",
            "ยืนยันข้อมูลผู้ป่วยและผู้ส่งตรวจก่อนเลือกการทดสอบ ในระบบคุณภาพ การระบุตัวตนผิดมีความเสี่ยงมากกว่าการกรอกช้า",
            "เพิ่มกลุ่มสิ่งส่งตรวจให้ตรงกับสิ่งที่ห้องปฏิบัติการจะได้รับจริง หนึ่งคำขอมีหลาย specimen groups ได้ และแต่ละกลุ่มอาจมีหลาย service หรือ panel",
            "อัปโหลดเอกสารแนบตั้งแต่ขั้นตอนคำขอ หากงานนั้นต้องอาศัยใบคำขอ กระดาษส่งตรวจ เอกสารยินยอม หรือข้อมูลทางคลินิก",
            "ถ้าคำขอไม่ครบ อย่าปล่อยให้ดูเหมือนครบถ้วน ให้ hold หรือส่งกลับพร้อมเหตุผล เพื่อให้ audit trail ตรงกับความจริง",
        ])),
    ],
))

ARTICLES.append(chapter(
    "06 Sample and Analysis Workflow",
    "This is the analytical spine of the system: accession, sample state, worksheet, run, QC, and result capture.",
    "这是系统的分析主干：接样、状态流转、worksheet、run、QC 和结果采集。",
    "นี่คือแกนหลักของการวิเคราะห์ในระบบ: การ accession, สถานะตัวอย่าง, worksheet, run, QC และการบันทึกผล",
    [
        figure("__IMG_SAMPLE__", "Sample record showing accession state, review fields, and laboratory metadata.", "样本记录展示接样状态、审核字段和实验室元数据。", "ระเบียนตัวอย่างที่แสดงสถานะ accession ช่องทบทวน และข้อมูลเมตาของห้องปฏิบัติการ"),
        figure("__IMG_INSTRUMENT_RUN__", "Instrument Run form used to group batches and sample sheet execution.", "Instrument Run 表单用于管理批次与 sample sheet 执行。", "ฟอร์ม Instrument Run ใช้จัดกลุ่ม batch และควบคุม sample sheet"),
        card("Operational sequence", ol([
            "Receive or accession the specimen only after identity, request linkage, specimen condition, and container information are checked.",
            "Move the work into worksheet or instrument run according to department workflow. Manual departments may use worksheets; molecular or batched departments should use runs and plates.",
            "Record QC, calibration status, environmental readiness, and sanitation status before starting a run when those controls are required.",
            "Enter results manually only when instrument integration is not available or when the method requires expert interpretation.",
            "If retest or manual review is needed, route the work there deliberately instead of overwriting prior values.",
        ])),
    ],
    [
        card("分析流程顺序", ol([
            "只有在核对身份、申请对应关系、标本状态和容器信息之后，才进行接样/入组。",
            "按科室流程将工作推入 worksheet 或 instrument run。手工科室可偏向 worksheet，分子或批量科室应更多使用 run 和 plate。",
            "在启动 run 之前，如有要求，应先确认 QC、校准、环境状态和清洁消毒状态。",
            "只有在没有仪器接口，或方法本身需要专家判断时，才手工录入结果。",
            "如果需要复检或人工复核，不要直接覆盖旧值，应将工作明确路由到对应队列。",
        ])),
    ],
    [
        card("ลำดับการวิเคราะห์", ol([
            "รับหรือ accession ตัวอย่างต่อเมื่อยืนยันตัวตน ความเชื่อมโยงกับคำขอ สภาพสิ่งส่งตรวจ และข้อมูลภาชนะเรียบร้อยแล้ว",
            "ส่งงานเข้า worksheet หรือ instrument run ตามเวิร์กโฟลว์ของแผนก แผนกที่ทำมืออาจใช้ worksheet มากกว่า ส่วนงานโมเลกุลหรือแบบ batch ควรใช้ run และ plate",
            "ก่อนเริ่ม run ให้ยืนยัน QC สถานะการสอบเทียบ ความพร้อมด้านสิ่งแวดล้อม และสถานะ sanitation หากเป็นข้อกำหนดของกระบวนการนั้น",
            "บันทึกผลด้วยมือเฉพาะเมื่อไม่มีการเชื่อมต่อเครื่องมือ หรือเมื่อวิธีทดสอบต้องอาศัยการตีความจากผู้เชี่ยวชาญ",
            "ถ้าต้อง retest หรือ manual review ให้ส่งงานไปยังคิวที่เหมาะสม อย่าเขียนทับค่าก่อนหน้าแบบไม่มีร่องรอย",
        ])),
    ],
))

ARTICLES.append(chapter(
    "07 Review, Report, and Portal",
    "Report release is not a print action. It is the controlled conclusion of the laboratory workflow.",
    "报告发布不是点一下导出 PDF，而是实验室流程的受控结论。",
    "การปล่อยรายงานไม่ใช่แค่การกดพิมพ์ PDF แต่คือผลสรุปที่ควบคุมแล้วของเวิร์กโฟลว์ห้องปฏิบัติการ",
    [
        figure("__IMG_PORTAL_REPORT__", "H5 report page presented to a portal user after release.", "Portal 用户在报告发布后看到的 H5 报告页面。", "หน้า H5 report ที่ผู้ใช้พอร์ทัลเห็นหลังจากรายงานถูกปล่อย"),
        card("Release discipline", ul([
            "Technical review and medical review are separate responsibilities. The system should not be used to hide that separation.",
            "Release blockers include incomplete review, failed QC, overdue method validation, missing signatures, unresolved change control gates, calibration restrictions, and other configured quality constraints.",
            "Portal release should be intentional: the user sees what the laboratory has officially released, not internal draft interpretation or pending technical work.",
        ])),
        card("Portal expectations", ul([
            "Personal users should see only their permitted requests and reports.",
            "Institution users may see batch-related work according to organizational rules.",
            "H5 report is the interactive view; PDF is the printable or shareable output. Both must come from approved templates and released data.",
            "AI interpretation can assist understanding, but it must never replace approved laboratory conclusions or mandatory medical review.",
        ])),
    ],
    [
        card("发布纪律", ul([
            "技术审核和医学审核是不同职责，系统不应用来掩盖这种分离。",
            "放行阻断项包括：审核未完成、QC 失败、方法学验证超期、签名缺失、变更控制未关闭、校准限制及其他质量约束。",
            "Portal 发布必须是有意识的动作：用户应看到实验室正式发布的内容，而不是内部草稿或待处理结果。",
        ])),
        card("Portal 端应满足的预期", ul([
            "个人用户只能看到自己被授权查看的申请和报告。",
            "机构用户可按机构规则看到批量业务内容。",
            "H5 报告是交互式查看界面，PDF 是打印或外发输出，两者都必须基于正式模板和已发布数据。",
            "AI 解读可以辅助理解，但绝不能替代实验室正式结论或必须的医学审核。",
        ])),
    ],
    [
        card("วินัยในการปล่อยรายงาน", ul([
            "Technical review และ medical review เป็นคนละหน้าที่ ระบบไม่ควรถูกใช้เพื่อซ่อนการแยกหน้าที่นี้",
            "release blockers รวมถึงการทบทวนไม่ครบ QC ไม่ผ่าน method validation หมดอายุ ลายเซ็นไม่ครบ change control ยังไม่ปิด ข้อจำกัดจากการสอบเทียบ และข้อกำหนดคุณภาพอื่น ๆ",
            "การปล่อยรายงานไปยังพอร์ทัลต้องเป็นการกระทำที่ตั้งใจ ผู้ใช้ควรเห็นเฉพาะสิ่งที่ห้องปฏิบัติการปล่อยอย่างเป็นทางการ ไม่ใช่ draft ภายใน",
        ])),
        card("ความคาดหวังของพอร์ทัล", ul([
            "ผู้ใช้ส่วนบุคคลควรเห็นเฉพาะคำขอและรายงานที่ตนมีสิทธิ์",
            "ผู้ใช้สถาบันอาจเห็นงานแบบ batch ตามกติกาขององค์กร",
            "H5 report คือมุมมองแบบโต้ตอบ ส่วน PDF คือผลลัพธ์สำหรับพิมพ์หรือส่งต่อ ทั้งสองอย่างต้องมาจาก template ที่อนุมัติแล้วและข้อมูลที่ถูกปล่อยแล้ว",
            "AI interpretation ช่วยให้เข้าใจง่ายขึ้นได้ แต่ห้ามแทนที่ข้อสรุปที่อนุมัติแล้วหรือ medical review ที่จำเป็น",
        ])),
    ],
))

ARTICLES.append(chapter(
    "08 Institutional and Batch Workflow",
    "Institutions require more than a portal account. They need scope, pricing, templates, and accountability rules.",
    "机构业务不只是开一个 Portal 账号，还需要服务范围、价格、模板和责任规则。",
    "ลูกค้าองค์กรไม่ใช่แค่มีบัญชีพอร์ทัล แต่ต้องมีขอบเขตบริการ ราคา เทมเพลตรายงาน และกติกาความรับผิดชอบ",
    [
        figure("__IMG_MENU_OPERATIONS__", "Operations menu where institutional intake, samples, batch work, and custody are managed.", "Operations 菜单是机构接样、样本、批量处理和 custody 的主要入口。", "เมนู Operations เป็นจุดหลักสำหรับรับงานลูกค้าองค์กร ตัวอย่าง งานแบบ batch และ chain of custody"),
        card("Institution setup model", ul([
            "Create the institution as a company/contact hierarchy, then assign portal users, request type, allowed catalog scope, default report template, and contract pricing.",
            "Use physicians and departments under the institution so requests preserve clinical ownership and can be filtered or audited correctly.",
            "Use batch-oriented workflow for customers who submit multiple specimens together, especially molecular panels, population screening, or referral collections.",
        ])),
        card("When to use referral flow", ul([
            "Use referral when your laboratory receives and controls the specimen, but external testing or a specific specialist laboratory performs part of the analytical work.",
            "Referral records should show the referral laboratory, status, documents, conformity checks, and return result timing.",
            "Do not use referral as a shortcut for poor internal routing. Use it only when external service governance is truly required.",
        ])),
    ],
    [
        card("机构配置模型", ul([
            "先把机构建立为公司/联系人层级，再绑定 portal 用户、request type、允许目录范围、默认报告模板和合同价格。",
            "医生和科室应挂在机构下面，这样申请保留临床归属，也便于筛选和追溯。",
            "对于一次送来多份标本的客户，尤其是分子检测、筛查项目、转运送检，建议使用批量导向流程。",
        ])),
        card("何时使用委外流程", ul([
            "当样本由你方接收和控制，但检测或其中一部分分析工作由外部实验室完成时，应使用委外流程。",
            "委外记录必须体现委外实验室、状态、文件、符合性检查和结果返回时点。",
            "不要把委外当成内部流程设计不清的替代品，只有确实需要外部服务治理时才使用。",
        ])),
    ],
    [
        card("รูปแบบการตั้งค่าลูกค้าองค์กร", ul([
            "สร้างสถาบันในรูปแบบ company/contact hierarchy จากนั้นกำหนดผู้ใช้พอร์ทัล request type ขอบเขตแคตตาล็อกที่อนุญาต report template เริ่มต้น และราคาตามสัญญา",
            "ให้แพทย์และแผนกอยู่ใต้สถาบัน เพื่อให้คำขอเก็บความเป็นเจ้าของทางคลินิกและตรวจสอบย้อนหลังได้ถูกต้อง",
            "สำหรับลูกค้าที่ส่งหลายสิ่งส่งตรวจพร้อมกัน โดยเฉพาะ panel แบบโมเลกุล งานคัดกรอง หรือการรับส่งต่อจำนวนมาก ควรใช้เวิร์กโฟลว์แบบ batch",
        ])),
        card("เมื่อใดควรใช้ referral", ul([
            "ใช้ referral เมื่อห้องปฏิบัติการของคุณเป็นผู้รับและควบคุมตัวอย่าง แต่มีการส่งงานตรวจบางส่วนหรือทั้งหมดไปยังห้องปฏิบัติการภายนอก",
            "ระเบียน referral ควรแสดงห้องปฏิบัติการปลายทาง สถานะ เอกสาร การตรวจ conformity และเวลาที่ได้รับผลกลับ",
            "อย่าใช้ referral เพื่อชดเชยการจัดเส้นทางภายในที่ไม่ดี ใช้เฉพาะเมื่อจำเป็นต้องควบคุมบริการภายนอกจริง ๆ",
        ])),
    ],
))

ARTICLES.append(chapter(
    "09 Administration and Integrations",
    "This chapter connects laboratory operations with governance, maintenance, sanitation, AI, and external interfaces.",
    "本章说明实验室运营如何与治理、维护保养、清洁消毒、AI 和外部接口联动。",
    "บทนี้เชื่อมโยงการปฏิบัติการห้องปฏิบัติการกับ governance, maintenance, sanitation, AI และอินทิเกรชันภายนอก",
    [
        figure("__IMG_CHANGE_CONTROL__", "Change Control for controlled updates to methods, templates, rules, or operational records.", "变更控制用于受控管理方法、模板、规则和运营记录的变更。", "Change Control ใช้ควบคุมการเปลี่ยนแปลงของวิธี เทมเพลต กติกา และบันทึกการปฏิบัติงาน"),
        figure("__IMG_RISK_REGISTER__", "Risk Register used for laboratory risk identification and mitigation tracking.", "Risk Register 用于记录实验室风险识别与缓解措施。", "Risk Register ใช้บันทึกความเสี่ยงและการติดตามมาตรการลดความเสี่ยง"),
        figure("__IMG_CALIBRATION__", "Calibration record linked to laboratory instrument governance.", "校准记录与实验室仪器治理联动。", "ระเบียนการสอบเทียบที่เชื่อมกับการกำกับดูแลเครื่องมือห้องปฏิบัติการ"),
        figure("__IMG_SANITATION_PLAN__", "Sanitation Plan for room or equipment cleaning and disinfection tasks.", "Sanitation Plan 用于房间或设备的清洁/消毒计划。", "Sanitation Plan ใช้กำหนดแผนการทำความสะอาด/ฆ่าเชื้อสำหรับห้องหรืออุปกรณ์"),
        card("Governance linkage model", ul([
            "Change Control governs what may change and when the change can become effective.",
            "Governance Evidence stores the electronic proof of approvals, signatures, validation, and linked records.",
            "Risk Register and CAPA absorb failures, overdue tasks, sanitation issues, calibration failures, and governance concerns.",
            "Maintenance manages equipment and facilities; the laboratory module adds calibration and sanitation discipline on top of it.",
        ])),
        card("Integration principles", ul([
            "Use REST or HL7 interfaces only after the internal data model is stable. Integration does not fix poor master data.",
            "Keep interface endpoints, authentication, AI provider settings, and report templates under controlled change.",
            "Whenever an external interface changes interpretation, scope, or field mapping, run change control and keep evidence in Documents or Governance Evidence.",
        ])),
    ],
    [
        card("治理联动模型", ul([
            "Change Control 决定哪些内容可以改、在什么条件下才能生效。",
            "Governance Evidence 负责保留审批、签名、验证与关联记录的电子证据。",
            "Risk Register 和 CAPA 用来吸收失败、逾期、清洁消毒问题、校准失败和治理风险。",
            "Maintenance 管设备和设施，实验室模块在其基础上增加校准与清洁消毒纪律。",
        ])),
        card("接口与系统联动原则", ul([
            "只有在内部数据模型稳定后再做 REST 或 HL7 接口。接口不能替代混乱的主数据治理。",
            "接口端点、鉴权方式、AI 配置、报告模板都应纳入受控变更。",
            "凡是外部接口改变了解释逻辑、范围或字段映射，都应走变更控制，并在 Documents 或 Governance Evidence 中留证。",
        ])),
    ],
    [
        card("โมเดลการเชื่อมโยง governance", ul([
            "Change Control กำหนดว่าสิ่งใดเปลี่ยนได้ และเมื่อใดการเปลี่ยนแปลงจึงมีผล",
            "Governance Evidence เก็บหลักฐานอิเล็กทรอนิกส์ของการอนุมัติ ลายเซ็น การตรวจยืนยัน และระเบียนที่เชื่อมโยงกัน",
            "Risk Register และ CAPA รองรับความล้มเหลว งานค้างเกินกำหนด ปัญหา sanitation ความล้มเหลวของการสอบเทียบ และความเสี่ยงด้าน governance",
            "Maintenance จัดการอุปกรณ์และสถานที่ ส่วนโมดูลห้องปฏิบัติการเพิ่มวินัยด้าน calibration และ sanitation ทับลงไป",
        ])),
        card("หลักการอินทิเกรชัน", ul([
            "ใช้ REST หรือ HL7 หลังจากข้อมูลภายในนิ่งแล้วเท่านั้น อินทิเกรชันไม่สามารถแก้ master data ที่ออกแบบไม่ดีได้",
            "endpoint, authentication, การตั้งค่า AI และ report templates ควรถูกควบคุมผ่าน change control",
            "เมื่ออินทิเกรชันภายนอกเปลี่ยนตรรกะการแปลผล ขอบเขต หรือ field mapping ให้เปิด change control และเก็บหลักฐานไว้ใน Documents หรือ Governance Evidence",
        ])),
    ],
))

ARTICLES.append(chapter(
    "10 FAQ and Go-Live Checklist",
    "Use this chapter during readiness review, onboarding refresh, and post-go-live stabilization.",
    "本章适合用于上线检查、培训复盘和上线后稳定期。",
    "ใช้บทนี้ในช่วง readiness review การทบทวนการอบรม และการประคองระบบหลัง go-live",
    [
        card("Go-live checklist", ul([
            "Confirm language packs, groups, request types, departments, physicians, and portal access.",
            "Validate at least one service, one panel, one dynamic form, one report template, one interpretation path, and one AI scenario.",
            "Test request to report flow, institution flow, portal viewing, PDF download, and if applicable API result import.",
            "Confirm calibration schedules, sanitation plans, governance evidence workflow, and change control references.",
            "Verify that no team keeps mandatory paper records outside the system unless legally required and explicitly controlled.",
        ])),
        card("Common mistakes", ul([
            "Creating free-text master data during daily work instead of controlled records.",
            "Skipping request type design and then trying to fix personal vs institutional logic later.",
            "Using portal access before confirming data visibility rules.",
            "Treating AI output as final laboratory conclusion instead of an auxiliary explanation.",
            "Publishing reports without confirming governance blockers, review separation, and evidence completeness.",
        ])),
    ],
    [
        card("上线检查表", ul([
            "确认语言包、权限组、request type、科室、医生和 portal 访问已经准备好。",
            "至少验证 1 个 service、1 个 panel、1 个动态表单、1 个报告模板、1 条解释路径和 1 个 AI 场景。",
            "走通申请到报告流程、机构流程、portal 查看、PDF 下载，以及如适用的 API 结果导入。",
            "确认校准计划、清洁消毒计划、治理证据流程和变更控制引用都已建立。",
            "确认团队没有在系统外另行保留必须记录的纸本流程，除非法律要求并已纳入控制。",
        ])),
        card("常见错误", ul([
            "在日常工作中临时创建自由文本主数据，而不是建立受控主记录。",
            "前期没有设计 request type，后期再想修正个人/机构逻辑，代价会很高。",
            "在未确认可见性规则前就开放 portal 给用户。",
            "把 AI 输出当作实验室最终结论，而不是辅助解释。",
            "未检查治理阻断、审核分离和证据完整性就发布报告。",
        ])),
    ],
    [
        card("เช็กลิสต์ก่อน go-live", ul([
            "ยืนยัน language packs, groups, request types, departments, physicians และสิทธิ์พอร์ทัลให้พร้อม",
            "ทดสอบอย่างน้อย 1 service, 1 panel, 1 dynamic form, 1 report template, 1 เส้นทางการแปลผล และ 1 สถานการณ์ AI",
            "ทดสอบ flow ตั้งแต่ request ถึง report รวมถึงงานลูกค้าองค์กร การดูบนพอร์ทัล การดาวน์โหลด PDF และการนำเข้าผลผ่าน API ถ้ามี",
            "ยืนยันว่ามี calibration schedule, sanitation plan, governance evidence workflow และ change control references พร้อมใช้งาน",
            "ยืนยันว่าไม่มีการเก็บบันทึกกระดาษนอกระบบสำหรับรายการที่ควรเป็นดิจิทัล ยกเว้นกรณีกฎหมายกำหนดและมีการควบคุมอย่างชัดเจน",
        ])),
        card("ข้อผิดพลาดที่พบบ่อย", ul([
            "สร้าง master data แบบ free-text ระหว่างงานประจำวันแทนที่จะใช้ record ที่ควบคุมแล้ว",
            "ละเลยการออกแบบ request type ตั้งแต่ต้น แล้วค่อยมาพยายามแก้ตรรกะส่วนบุคคล/สถาบันภายหลัง",
            "เปิดให้ใช้พอร์ทัลก่อนยืนยันกติกาการมองเห็นข้อมูล",
            "ถือว่า AI คือข้อสรุปสุดท้ายของห้องปฏิบัติการ แทนที่จะเป็นเพียงคำอธิบายช่วย",
            "ปล่อยรายงานโดยไม่ตรวจ governance blockers การแยกบทบาทผู้ทบทวน และความครบถ้วนของหลักฐาน",
        ])),
    ],
))

ARTICLES.append(chapter(
    "Laboratory Menus Reference (EN/ZH/TH)",
    "Use this menu map when onboarding staff or when simplifying access by role.",
    "本菜单参考适用于员工培训或按岗位精简权限时使用。",
    "เอกสารอ้างอิงเมนูนี้เหมาะสำหรับ onboarding หรือกำหนดสิทธิ์ตามบทบาท",
    [
        figure("__IMG_MENU_OPERATIONS__", "Operations menu groups for daily operational work.", "Operations 菜单分组，覆盖日常运营工作。", "กลุ่มเมนู Operations สำหรับงานปฏิบัติการประจำวัน"),
        figure("__IMG_MENU_QUALITY__", "Quality menu groups for review, governance, QC, and compliance.", "Quality 菜单分组，覆盖审核、治理、QC 与合规。", "กลุ่มเมนู Quality สำหรับ review, governance, QC และ compliance"),
        figure("__IMG_MENU_CONFIGURATION__", "Configuration menu groups for setup and controlled changes.", "Configuration 菜单分组，覆盖配置与受控变更。", "กลุ่มเมนู Configuration สำหรับการตั้งค่าและการเปลี่ยนแปลงที่ควบคุม"),
        card("Operations", ul([
            "<b>Front Desk</b>: request entry, triage, quotations, preauthorization, client-facing intake.",
            "<b>Billing</b>: invoice-facing workflow related to requests and institutional services.",
            "<b>Samples & Processing</b>: accession, sample records, status management, processing queues.",
            "<b>Workbenches & Tasks</b>: worksheets, analyst work queues, run execution, bench activities.",
            "<b>Interfaces & Imports</b>: results import, channel records, interface operations.",
            "<b>Chain of Custody</b>: batch chain, transfer, investigation, and manifest tracking.",
            "<b>Specialty Testing</b>: pathology, referral, and specialty workflows.",
        ])),
        card("Quality", ul([
            "<b>Review Queues</b>: verification and release-facing queues.",
            "<b>Validation, AI & Retest</b>: result interpretation, validation, repeat, and AI support.",
            "<b>QC & EQA</b>: quality control and proficiency programs.",
            "<b>Risk, CAPA & Compliance</b>: risk, nonconformance, CAPA, sanitation, waste, governance issues.",
            "<b>Governance & Interfaces</b>: change control, evidence, protocols, access, interface governance.",
            "<b>Reporting & Traceability</b>: report publication, dispatch, traceability history.",
            "<b>Training, Authorization & KPI</b>: competencies, permissions, training, KPI review.",
        ])),
        card("Configuration", ul([
            "<b>Test Catalog & Forms</b>: services, panels, request types, dynamic forms.",
            "<b>Reports, Interpretation & AI</b>: report templates, interpretation profiles, AI settings.",
            "<b>Workflow, SOP & Rules</b>: SOP, workflow routes, governance rules, release conditions.",
            "<b>Interfaces & Protocols</b>: endpoint, protocol, channel, mapping configuration.",
            "<b>Organization, People & Access</b>: departments, physicians, patients, personnel, security-linked setup.",
            "<b>Exceptions & SLA</b>: exception templates, breach rules, and turnaround standards.",
            "<b>Supplies, Storage & Instruments</b>: units, materials, storage, instruments, sanitation agents.",
            "<b>Commerce & Contracts</b>: institutional pricing, packages, templates, and contract behavior.",
        ])),
    ],
    [
        card("Operations", ul([
            "<b>Front Desk</b>：申请录入、分流、报价、预授权、面向客户的受理入口。",
            "<b>Billing</b>：与申请和机构服务相关的财务/账单流程。",
            "<b>Samples & Processing</b>：接样、样本记录、状态管理和处理队列。",
            "<b>Workbenches & Tasks</b>：worksheet、检测人员队列、run 执行和 bench 活动。",
            "<b>Interfaces & Imports</b>：结果导入、接口通道记录和接口操作。",
            "<b>Chain of Custody</b>：批次链路、转运、调查和清单追踪。",
            "<b>Specialty Testing</b>：病理、委外及专项检测流程。",
        ])),
        card("Quality", ul([
            "<b>Review Queues</b>：审核和发布相关队列。",
            "<b>Validation, AI & Retest</b>：结果验证、重复检测、AI 支持和解释。",
            "<b>QC & EQA</b>：室内质控和室间质评程序。",
            "<b>Risk, CAPA & Compliance</b>：风险、不符合、CAPA、清洁消毒、废弃物与治理问题。",
            "<b>Governance & Interfaces</b>：变更控制、治理证据、协议、权限与接口治理。",
            "<b>Reporting & Traceability</b>：报告发布、派发与追溯历史。",
            "<b>Training, Authorization & KPI</b>：能力、权限、培训与指标复盘。",
        ])),
        card("Configuration", ul([
            "<b>Test Catalog & Forms</b>：service、panel、request type、动态表单。",
            "<b>Reports, Interpretation & AI</b>：报告模板、解释模板、AI 配置。",
            "<b>Workflow, SOP & Rules</b>：SOP、流程路由、治理规则和发布条件。",
            "<b>Interfaces & Protocols</b>：端点、协议、通道和映射配置。",
            "<b>Organization, People & Access</b>：科室、医生、患者、人员和安全关联设置。",
            "<b>Exceptions & SLA</b>：异常模板、超期规则和时效标准。",
            "<b>Supplies, Storage & Instruments</b>：单位、物料、存储、仪器和清洁消毒剂。",
            "<b>Commerce & Contracts</b>：机构价格、套餐、模板和合同逻辑。",
        ])),
    ],
    [
        card("Operations", ul([
            "<b>Front Desk</b>: การรับคำขอ ใบเสนอราคา preauthorization และจุดรับงานจากลูกค้า",
            "<b>Billing</b>: งานด้านการเงินและใบแจ้งหนี้ที่เชื่อมกับคำขอและบริการลูกค้าองค์กร",
            "<b>Samples & Processing</b>: การรับตัวอย่าง ระเบียนตัวอย่าง การจัดการสถานะ และคิวประมวลผล",
            "<b>Workbenches & Tasks</b>: worksheet คิวของนักวิเคราะห์ การรันงาน และงานบนโต๊ะปฏิบัติการ",
            "<b>Interfaces & Imports</b>: การนำเข้าผล บันทึกช่องทางอินทิเกรชัน และงานเชื่อมต่อ",
            "<b>Chain of Custody</b>: การติดตาม batch การส่งต่อ การสอบสวน และ manifest",
            "<b>Specialty Testing</b>: พยาธิวิทยา referral และงานเฉพาะทาง",
        ])),
        card("Quality", ul([
            "<b>Review Queues</b>: คิวสำหรับการทบทวนและการปล่อยรายงาน",
            "<b>Validation, AI & Retest</b>: การยืนยันผล การตรวจซ้ำ AI และการแปลผล",
            "<b>QC & EQA</b>: โปรแกรมควบคุมคุณภาพและทดสอบความชำนาญ",
            "<b>Risk, CAPA & Compliance</b>: ความเสี่ยง nonconformance CAPA sanitation ของเสีย และงาน compliance",
            "<b>Governance & Interfaces</b>: change control governance evidence protocol สิทธิ์ และ governance ของ interface",
            "<b>Reporting & Traceability</b>: การปล่อยรายงาน การส่งมอบ และประวัติการติดตามย้อนหลัง",
            "<b>Training, Authorization & KPI</b>: ความสามารถ สิทธิ์ การอบรม และตัวชี้วัด",
        ])),
        card("Configuration", ul([
            "<b>Test Catalog & Forms</b>: services, panels, request types และ dynamic forms",
            "<b>Reports, Interpretation & AI</b>: report templates, interpretation profiles และการตั้งค่า AI",
            "<b>Workflow, SOP & Rules</b>: SOP, workflow routes, governance rules และ release conditions",
            "<b>Interfaces & Protocols</b>: endpoint, protocol, channel และ mapping",
            "<b>Organization, People & Access</b>: แผนก แพทย์ ผู้ป่วย บุคลากร และการตั้งค่าสิทธิ์",
            "<b>Exceptions & SLA</b>: exception templates, breach rules และมาตรฐาน turnaround",
            "<b>Supplies, Storage & Instruments</b>: หน่วย วัสดุ ที่เก็บ เครื่องมือ และสารทำความสะอาด",
            "<b>Commerce & Contracts</b>: ราคาลูกค้าองค์กร แพ็กเกจ เทมเพลต และตรรกะสัญญา",
        ])),
    ],
))

SLIDE_DEFS.extend([
    (10, "01 Welcome and Training Outcome", "What this training covers and what a new employee should be able to do afterward.", "__IMG_CONTROL_CENTER__", "<p><b>EN:</b> By the end of this course, a new employee should understand where work starts, how data moves through the laboratory, how governance records are created, and where Odoo Enterprise modules support paperless evidence. The goal is not memorizing every button. The goal is understanding the operating logic so each menu click has meaning.</p><p><b>ZH:</b> 完成本课程后，新员工应当理解工作从哪里开始、数据如何在实验室中流动、治理记录如何形成，以及 Odoo 企业版模块如何支撑无纸化证据。目标不是背按钮，而是理解运行逻辑。</p><p><b>TH:</b> เมื่อจบหลักสูตรนี้ พนักงานใหม่ควรเข้าใจว่างานเริ่มจากตรงไหน ข้อมูลไหลผ่านห้องปฏิบัติการอย่างไร บันทึกด้าน governance เกิดขึ้นได้อย่างไร และโมดูล Odoo Enterprise สนับสนุนหลักฐานแบบไร้กระดาษอย่างไร เป้าหมายไม่ใช่จำปุ่ม แต่คือเข้าใจตรรกะการทำงาน</p><ul><li><b>EN:</b> Use the Control Center as the daily home page. <b>ZH:</b> 把控制中心作为日常入口。 <b>TH:</b> ใช้ Control Center เป็นหน้าเริ่มต้นประจำวัน</li><li><b>EN:</b> Use the manual chapters as operational references, not just onboarding reading. <b>ZH:</b> 手册不仅是培训材料，也是日常作业参考。 <b>TH:</b> ใช้คู่มือเป็นเอกสารอ้างอิงระหว่างปฏิบัติงาน ไม่ใช่แค่อ่านตอน onboarding</li><li><b>EN:</b> Every important record should live inside the system or its linked enterprise modules. <b>ZH:</b> 重要记录应尽量留在系统内或其关联模块中。 <b>TH:</b> บันทึกสำคัญควรอยู่ในระบบหรือโมดูล Enterprise ที่เชื่อมกัน</li></ul>"),
    (20, "02 Enterprise Modules and Paperless Philosophy", "How Knowledge, Documents, Sign, Approvals, Maintenance, Employees, and BI support the laboratory.", "__IMG_MENU_CONFIGURATION__", "<p><b>EN:</b> The laboratory module is not designed to duplicate every enterprise function. Use Knowledge for manuals, Documents for controlled files, Sign for signatures, Approvals for routing, Maintenance for equipment and cleaning tasks, and BI for management review. This keeps the LIMS focused and makes paperless control realistic.</p><p><b>ZH:</b> 实验室模块不应重复所有企业级能力。Knowledge 用于手册，Documents 用于受控文件，Sign 用于签字，Approvals 用于审批，Maintenance 用于设备与清洁任务，BI 用于管理评审。这样才能让 LIMS 保持专业而不臃肿。</p><p><b>TH:</b> โมดูลห้องปฏิบัติการไม่ควรทำซ้ำทุกความสามารถระดับองค์กร ใช้ Knowledge สำหรับคู่มือ Documents สำหรับเอกสารควบคุม Sign สำหรับลายเซ็น Approvals สำหรับการอนุมัติ Maintenance สำหรับอุปกรณ์และงานทำความสะอาด และ BI สำหรับการทบทวนโดยฝ่ายบริหาร จึงจะทำงานไร้กระดาษได้จริง</p><ul><li><b>EN:</b> If a record needs approval, signature, and retention, think first about Enterprise modules, then link it back to the laboratory object.</li><li><b>ZH:</b> 凡是涉及审批、签字和长期留存的记录，应优先考虑企业版模块，再回连到实验室对象。</li><li><b>TH:</b> ถ้าระเบียนใดต้องมีการอนุมัติ ลายเซ็น และการเก็บรักษา ให้คิดถึงโมดูล Enterprise ก่อน แล้วค่อยผูกกลับมาที่วัตถุในห้องปฏิบัติการ</li></ul>"),
    (30, "03 Roles, Login, Language, and Control Center", "How staff should start the day and why role separation matters.", "__IMG_CONTROL_CENTER__", "<p><b>EN:</b> The Control Center should be the first internal screen every day. It summarizes pressure points, personal activities, and role-based queues. Reception, analysts, reviewers, quality staff, and managers should each use their own shortcut group rather than opening random menus.</p><p><b>ZH:</b> 控制中心应成为内部人员每天打开系统后的第一屏，它汇总了压力点、个人待办和岗位队列。不同角色应从自己的快捷区开始，而不是随机找菜单。</p><p><b>TH:</b> Control Center ควรเป็นหน้าจอแรกที่ผู้ใช้ภายในเปิดทุกวัน เพราะสรุปทั้งงานเร่งด่วน งานของตนเอง และคิวตามบทบาท Reception นักวิเคราะห์ ผู้ทบทวน เจ้าหน้าที่คุณภาพ และผู้จัดการควรเริ่มจากปุ่มลัดของตนเอง</p><ol><li><b>EN:</b> Confirm language preference so menu and portal text appear correctly.</li><li><b>ZH:</b> 先确认语言偏好，确保菜单与 Portal 文案正确显示。</li><li><b>TH:</b> ตรวจสอบภาษาที่ต้องการก่อน เพื่อให้เมนูและข้อความพอร์ทัลแสดงถูกต้อง</li><li><b>EN:</b> Open Today First to see the most urgent operational or governance items.</li><li><b>ZH:</b> 打开 Today First 先看最紧急的业务或治理事项。</li><li><b>TH:</b> เปิด Today First เพื่อดูงานเร่งด่วนด้านปฏิบัติการหรือ governance ก่อน</li></ol>"),
    (40, "04 Master Data and Base Setup", "How to keep request types, physicians, forms, and controlled values reliable.", "__IMG_REQUEST_TYPE__", "<p><b>EN:</b> Master data is where many hidden quality problems begin. If request types are vague, if physicians are duplicated, or if dynamic forms are inconsistent, every downstream request and report becomes harder to trust.</p><p><b>ZH:</b> 很多隐藏的质量问题都从主数据开始。如果 request type 含糊、医生重复、动态表单不一致，后续所有申请和报告都会变得不可靠。</p><p><b>TH:</b> ปัญหาคุณภาพที่ซ่อนอยู่จำนวนมากเริ่มต้นจาก master data หาก request type ไม่ชัดเจน แพทย์ซ้ำ หรือ dynamic forms ไม่สม่ำเสมอ คำขอและรายงานทั้งหมดจะเชื่อถือได้ยากขึ้น</p><ul><li><b>EN:</b> Review request types before portal rollout.</li><li><b>ZH:</b> 在开放 Portal 前先复核 request type。</li><li><b>TH:</b> ทบทวน request types ให้เสร็จก่อนเปิดใช้พอร์ทัล</li><li><b>EN:</b> Use controlled master records for sanitation, waste, and calibration types.</li><li><b>ZH:</b> 清洁消毒、废弃物、校准类型应使用受控主数据。</li><li><b>TH:</b> ประเภท sanitation ของเสีย และการสอบเทียบควรใช้ข้อมูลหลักที่ควบคุมได้</li></ul>"),
    (50, "05 Services, Panels, Forms, Reports, and AI", "How the catalog determines operational behavior and portal output.", "__IMG_SERVICE__", "<p><b>EN:</b> Services define the technical test. Panels define what clients order. Dynamic forms add required case information. Report templates control output. AI settings add optional interpretation support. These pieces must be designed together, not independently.</p><p><b>ZH:</b> Service 定义技术检测实体，Panel 定义客户订购组合，动态表单补充病例信息，报告模板控制输出，AI 配置增加辅助解释。它们必须协同设计，而不能各自为政。</p><p><b>TH:</b> Service คือหน่วยการทดสอบทางเทคนิค Panel คือแพ็กเกจที่ลูกค้าสั่ง Dynamic forms เก็บข้อมูลเพิ่มเติม Report templates ควบคุมผลลัพธ์ และ AI เป็นส่วนเสริมด้านการตีความ สิ่งเหล่านี้ต้องถูกออกแบบร่วมกัน</p><ul><li><b>EN:</b> Decide result structure before making the service available for ordering.</li><li><b>ZH:</b> 在 service 对外开放前，先确定结果结构。</li><li><b>TH:</b> กำหนดโครงสร้างผลให้ชัดก่อนเปิดให้สั่ง service นั้น</li><li><b>EN:</b> Use institution-specific templates when the customer contract requires a different output style.</li><li><b>ZH:</b> 当合同要求不同输出风格时，应为机构绑定特定报告模板。</li><li><b>TH:</b> ถ้าสัญญากับลูกค้ากำหนดรูปแบบรายงานต่างกัน ให้ใช้เทมเพลตเฉพาะสถาบัน</li></ul>"),
    (60, "06 Request, Sample, Analysis, Worksheet, and Run", "The operational chain from intake to result production.", "__IMG_SAMPLE__", "<p><b>EN:</b> Once a request is approved, the laboratory should operate specimen-first. Accession integrity, specimen grouping, and analytical routing are more important than cosmetic form completion. Use worksheets and runs to reflect real work, not just to satisfy the software.</p><p><b>ZH:</b> 申请通过后，实验室应以标本为中心运转。接样准确性、标本分组和分析路由，比表单看起来填满了更重要。worksheet 和 run 应真实反映工作，而不是只为了满足系统。</p><p><b>TH:</b> หลังคำขอได้รับอนุมัติ ห้องปฏิบัติการควรทำงานโดยยึดตัวอย่างเป็นศูนย์กลาง ความถูกต้องของ accession การจัดกลุ่มตัวอย่าง และการกำหนดเส้นทางงานวิเคราะห์สำคัญกว่าการทำให้ฟอร์มดูกรอกครบ worksheet และ run ควรสะท้อนงานจริง</p><ul><li><b>EN:</b> Receive the specimen only after identity and condition checks.</li><li><b>ZH:</b> 样本只有在身份和状态核对完成后才接收。</li><li><b>TH:</b> รับตัวอย่างต่อเมื่อยืนยันตัวตนและสภาพเรียบร้อยแล้ว</li><li><b>EN:</b> Use run/plate logic for batched departments and worksheet logic for manual benches where appropriate.</li><li><b>ZH:</b> 批量科室多用 run/plate，手工科室视情况使用 worksheet。</li><li><b>TH:</b> ใช้ run/plate กับแผนกที่ทำงานแบบ batch และใช้ worksheet กับงาน manual ตามความเหมาะสม</li></ul>"),
    (70, "07 Review, Release, Report, and Portal", "How to finish the job safely and communicate only approved information.", "__IMG_PORTAL_REPORT__", "<p><b>EN:</b> Report release is a controlled act. Reviewers must verify that technical review, medical review, quality blockers, and evidence rules are complete. Portal users should see only the released truth, not internal work-in-progress.</p><p><b>ZH:</b> 报告发布是受控动作。审核人员必须确认技术审核、医学审核、质量阻断和证据规则已经满足。Portal 用户只能看到正式发布的真实结果，而不能看到内部处理中内容。</p><p><b>TH:</b> การปล่อยรายงานเป็นการกระทำที่ควบคุม ผู้ทบทวนต้องยืนยันว่า technical review, medical review, quality blockers และกติกาหลักฐานครบถ้วนแล้ว ผู้ใช้พอร์ทัลควรเห็นเฉพาะความจริงที่ถูกปล่อยอย่างเป็นทางการ</p><ul><li><b>EN:</b> H5 and PDF reports must come from released data and approved templates.</li><li><b>ZH:</b> H5 和 PDF 都必须来自已发布数据和受控模板。</li><li><b>TH:</b> ทั้ง H5 และ PDF ต้องมาจากข้อมูลที่ปล่อยแล้วและเทมเพลตที่ได้รับอนุมัติ</li><li><b>EN:</b> AI text is supportive content, not a substitute for review responsibility.</li><li><b>ZH:</b> AI 文本是辅助说明，不能替代审核责任。</li><li><b>TH:</b> ข้อความจาก AI เป็นเพียงข้อมูลสนับสนุน ไม่ใช่สิ่งแทนหน้าที่การทบทวน</li></ul>"),
    (80, "08 Governance: QC, EQA, Change, Risk, CAPA, Evidence", "How the quality system becomes operational inside the software.", "__IMG_CHANGE_CONTROL__", "<p><b>EN:</b> ISO readiness is not reached by writing policies alone. It becomes real when change control, risk, CAPA, QC review, evidence collection, and approval records live inside the daily system. Governance should not feel separate from operations; it should interrupt operations when quality boundaries are crossed.</p><p><b>ZH:</b> 仅靠写制度并不能达到 ISO 运作要求。只有当变更控制、风险、CAPA、QC 复核、证据留存和审批记录真正落在日常系统里，治理才算真正发生。治理不应游离于业务之外，而应在质量边界被突破时主动介入业务。</p><p><b>TH:</b> ความพร้อมด้าน ISO ไม่ได้เกิดจากการเขียนนโยบายอย่างเดียว แต่เกิดขึ้นเมื่อ change control, risk, CAPA, QC review, evidence collection และ approval records อยู่ในระบบการทำงานประจำวันจริง ๆ Governance ไม่ควรถูกแยกจาก operations แต่ควรเข้ามาควบคุมเมื่อคุณภาพข้ามขอบเขตที่ยอมรับได้</p><ul><li><b>EN:</b> Use Change Control whenever meaning, scope, template, interface, or workflow changes.</li><li><b>ZH:</b> 凡是涉及含义、范围、模板、接口或流程变化，都应使用 Change Control。</li><li><b>TH:</b> ใช้ Change Control ทุกครั้งที่มีการเปลี่ยนความหมาย ขอบเขต เทมเพลต อินทิเกรชัน หรือเวิร์กโฟลว์</li><li><b>EN:</b> Use Risk and CAPA when something fails, trends poorly, or threatens control.</li><li><b>ZH:</b> 当出现失败、趋势恶化或控制风险时，应使用 Risk 与 CAPA。</li><li><b>TH:</b> ใช้ Risk และ CAPA เมื่อเกิดความล้มเหลว แนวโน้มไม่ดี หรือมีภัยต่อการควบคุม</li></ul>"),
    (90, "09 Maintenance, Calibration, Sanitation, and Waste", "Daily environmental and equipment control in a paperless laboratory.", "__IMG_SANITATION_PLAN__", "<p><b>EN:</b> Maintenance is the backbone for equipment and facility objects. The laboratory module then adds calibration discipline, sanitation planning, overdue control, waste governance, and linked evidence. Daily cleaning and disinfection should not live in paper binders if the laboratory claims to be digital.</p><p><b>ZH:</b> Maintenance 是设备和设施对象的基础，实验室模块在其上增加校准纪律、清洁消毒计划、逾期控制、废弃物治理和证据联动。如果实验室强调数字化，日常清洁消毒就不应继续留在纸质记录本里。</p><p><b>TH:</b> Maintenance เป็นฐานของวัตถุอุปกรณ์และสถานที่ จากนั้นโมดูลห้องปฏิบัติการจึงเพิ่มวินัยด้าน calibration, sanitation, overdue control, waste governance และหลักฐานที่เชื่อมกัน หากห้องปฏิบัติการมุ่งสู่ดิจิทัล บันทึกทำความสะอาดประจำวันไม่ควรอยู่ในแฟ้มกระดาษ</p><ul><li><b>EN:</b> Link instruments to Maintenance equipment, then manage calibration from the laboratory side.</li><li><b>ZH:</b> 先将实验室仪器关联到 Maintenance 设备，再从实验室侧管理校准。</li><li><b>TH:</b> ผูกเครื่องมือห้องปฏิบัติการเข้ากับ Maintenance equipment ก่อน แล้วค่อยจัดการ calibration จากฝั่งห้องปฏิบัติการ</li><li><b>EN:</b> Use Sanitation Plans for routine cleaning, disinfection, terminal cleaning, and environmental support activities.</li><li><b>ZH:</b> 使用 Sanitation Plan 管理日常清洁、消毒、终末消毒和环境支持活动。</li><li><b>TH:</b> ใช้ Sanitation Plan สำหรับงานทำความสะอาดประจำวัน การฆ่าเชื้อ การทำความสะอาดขั้นสุดท้าย และกิจกรรมสนับสนุนด้านสิ่งแวดล้อม</li></ul>"),
    (100, "10 Institutions, Contracts, Referrals, Interfaces, and API", "How the laboratory works with external organizations and systems.", "__IMG_MENU_OPERATIONS__", "<p><b>EN:</b> Institutional customers need controlled catalog scope, report templates, pricing, physicians, portal visibility, and escalation logic. Interfaces and APIs need equally strong discipline: a stable contract, clear authentication, and change-controlled mapping.</p><p><b>ZH:</b> 机构客户需要受控的目录范围、报告模板、价格、医生、Portal 可见性和升级逻辑。接口与 API 同样需要严格纪律：稳定契约、清晰鉴权和受控映射变更。</p><p><b>TH:</b> ลูกค้าองค์กรต้องมีขอบเขตแคตตาล็อก เทมเพลตรายงาน ราคา แพทย์ การมองเห็นบนพอร์ทัล และตรรกะการยกระดับที่ควบคุมได้ ส่วนอินทิเกรชันและ API ก็ต้องมีวินัยไม่แพ้กัน คือมีสัญญาที่ชัดเจน การยืนยันตัวตนที่แน่นอน และ mapping ที่ผ่าน change control</p><ul><li><b>EN:</b> Use referral only when external testing governance is genuinely required.</li><li><b>ZH:</b> 只有确实需要外部检测治理时才使用委外。</li><li><b>TH:</b> ใช้ referral เฉพาะเมื่อจำเป็นต้องกำกับงานตรวจภายนอกจริง ๆ</li><li><b>EN:</b> Keep API and interface documents aligned with actual routes and payloads.</li><li><b>ZH:</b> 保持 API/接口文档与实际路由和载荷一致。</li><li><b>TH:</b> รักษาเอกสาร API และ interface ให้ตรงกับ route และ payload จริงเสมอ</li></ul>"),
    (110, "11 Daily Role-Based Operating Routine", "A practical daily routine for reception, bench, review, quality, and managers.", "__IMG_CONTROL_CENTER__", "<p><b>EN:</b> New staff need a repeatable daily routine. Reception starts with requests to triage. Bench staff start with received samples and active runs. Reviewers start with results to verify and overdue blockers. Quality staff start with exceptions, QC rejects, and governance hotspots. Managers start with the control center snapshot.</p><p><b>ZH:</b> 新员工需要一套可重复的日常动作。前台先看待分流申请，检测人员先看已接收样本和进行中 run，审核人员先看待审核和逾期阻断，质量人员先看异常、QC reject 和治理热点，管理者先看控制中心总览。</p><p><b>TH:</b> พนักงานใหม่ต้องมี routine รายวันที่ทำซ้ำได้ Reception เริ่มจากคำขอที่รอ triage นักวิเคราะห์เริ่มจากตัวอย่างที่รับแล้วและ run ที่กำลังดำเนินอยู่ ผู้ทบทวนเริ่มจากผลที่รอตรวจและ blockers ที่ค้าง เจ้าหน้าที่คุณภาพเริ่มจาก exceptions, QC rejects และจุดเสี่ยง ส่วนผู้จัดการเริ่มจากภาพรวมใน control center</p><ol><li><b>EN:</b> Start from the Control Center, not from bookmarks.</li><li><b>ZH:</b> 从控制中心开始，而不是从收藏夹随便进入。</li><li><b>TH:</b> เริ่มจาก Control Center ไม่ใช่จาก bookmark แบบสุ่ม</li><li><b>EN:</b> Close activities before creating new shadow notes elsewhere.</li><li><b>ZH:</b> 优先在系统里关闭待办，不要另建影子记录。</li><li><b>TH:</b> ปิดกิจกรรมในระบบก่อน อย่าไปสร้างบันทึกเงานอกระบบ</li></ol>"),
    (120, "12 Go-Live Checklist and Common Mistakes", "How to stabilize the site after training and before production dependence increases.", "__IMG_MENU_QUALITY__", "<p><b>EN:</b> A successful rollout does not end with configuration. It ends when staff follow the intended routine, governance records are complete, portal visibility is correct, and no hidden paper or spreadsheet dependency remains. Use this checklist weekly during the first stabilization month.</p><p><b>ZH:</b> 成功上线不等于配置结束，而是员工真正按预期使用系统、治理记录完整、Portal 可见性正确、并且没有隐藏的纸本或表格依赖。建议在上线后第一个月每周复核一次本页内容。</p><p><b>TH:</b> การ rollout ที่สำเร็จไม่ได้จบที่การตั้งค่า แต่จบเมื่อพนักงานทำตาม routine ที่กำหนดไว้ ระเบียน governance ครบถ้วน การมองเห็นบนพอร์ทัลถูกต้อง และไม่มีการพึ่งพากระดาษหรือสเปรดชีตที่ซ่อนอยู่ แนะนำให้ใช้เช็กลิสต์นี้ทุกสัปดาห์ในเดือนแรกหลัง go-live</p><ul><li><b>EN:</b> Verify language, menu, and access clarity with real users.</li><li><b>ZH:</b> 用真实用户验证语言、菜单和权限清晰度。</li><li><b>TH:</b> ตรวจสอบภาษา เมนู และสิทธิ์กับผู้ใช้จริง</li><li><b>EN:</b> Review recurring governance tasks before they become silent failures.</li><li><b>ZH:</b> 在治理类周期任务变成无声失败之前，定期复核它们。</li><li><b>TH:</b> ทบทวนงาน governance ที่เกิดซ้ำก่อนที่จะกลายเป็นความล้มเหลวแบบเงียบ ๆ</li></ul>"),
])


SECTION_DEFS = [
    {"sequence": 5, "name": "Section 1 - Foundation, Enterprise, and Roles / 第一部分：基础、企业版与岗位 / ส่วนที่ 1 - พื้นฐาน Enterprise และบทบาท"},
    {"sequence": 45, "name": "Section 2 - Catalog, Requests, Samples, and Testing / 第二部分：目录、申请、样本与检测 / ส่วนที่ 2 - แคตตาล็อก คำขอ ตัวอย่าง และการทดสอบ"},
    {"sequence": 75, "name": "Section 3 - Review, Governance, Environment, and Compliance / 第三部分：审核、治理、环境与合规 / ส่วนที่ 3 - การทบทวน การกำกับดูแล สิ่งแวดล้อม และข้อกำกับ"},
    {"sequence": 105, "name": "Section 4 - Interfaces, Daily Routine, and Final Competency / 第四部分：接口、日常运行与最终胜任力 / ส่วนที่ 4 - การเชื่อมต่อ งานประจำวัน และความสามารถขั้นสุดท้าย"},
]

QUIZ_DEFS = [
    {
        "sequence": 35,
        "name": "Quiz 1 - Foundation and Setup",
        "description": "Checkpoint quiz covering system philosophy, enterprise modules, roles, and base setup.",
        "completion_time": 10,
        "quiz_first_attempt_reward": 10,
        "questions": [
            {
                "sequence": 10,
                "question": "EN: Which page should internal staff use as the daily starting point?\nZH: ????????????????????\nTH: ????????????????????????????????????????????????",
                "answers": [
                    {"sequence": 10, "text": "EN: Control Center\nZH: ????\nTH: Control Center", "is_correct": True},
                    {"sequence": 20, "text": "EN: Product list\nZH: ????\nTH: ????????????", "is_correct": False},
                    {"sequence": 30, "text": "EN: Any random menu\nZH: ????\nTH: ???????????", "is_correct": False},
                    {"sequence": 40, "text": "EN: Email inbox\nZH: ??\nTH: ??????????", "is_correct": False},
                ],
            },
            {
                "sequence": 20,
                "question": "EN: Which Odoo Enterprise module should normally hold controlled SOP files?\nZH: ?? SOP ????????? Odoo ???????\nTH: ??????????? SOP ??????????????????????????????????? Odoo Enterprise?",
                "answers": [
                    {"sequence": 10, "text": "EN: Documents\nZH: ??\nTH: Documents", "is_correct": True},
                    {"sequence": 20, "text": "EN: Calendar\nZH: ??\nTH: ??????", "is_correct": False},
                    {"sequence": 30, "text": "EN: CRM\nZH: CRM\nTH: CRM", "is_correct": False},
                    {"sequence": 40, "text": "EN: Discuss only\nZH: ???\nTH: Discuss ????????", "is_correct": False},
                ],
            },
            {
                "sequence": 30,
                "question": "EN: Why is role separation important in ISO 15189-oriented operation?\nZH: ??? ISO 15189 ???????????????\nTH: ????????????????????????????????????????????????? ISO 15189?",
                "answers": [
                    {"sequence": 10, "text": "EN: It improves traceability and reduces incompatible self-approval\nZH: ??????????????????\nTH: ??????????????????????????????????????????????????????", "is_correct": True},
                    {"sequence": 20, "text": "EN: It makes menus longer\nZH: ??????\nTH: ????????????????", "is_correct": False},
                    {"sequence": 30, "text": "EN: It is only for finance teams\nZH: ????????\nTH: ??????????????????", "is_correct": False},
                    {"sequence": 40, "text": "EN: It removes the need for evidence\nZH: ???????\nTH: ???????????????????????", "is_correct": False},
                ],
            },
            {
                "sequence": 40,
                "question": "EN: Before opening request intake, which item should already be configured?\nZH: ????????????????????\nTH: ???????????????????????????? ???????????????????????????",
                "answers": [
                    {"sequence": 10, "text": "EN: Request types, departments, physicians, and access rules\nZH: ???????????????\nTH: ?????????? ???? ????? ???????????????", "is_correct": True},
                    {"sequence": 20, "text": "EN: Only the website banner\nZH: ???????\nTH: ????????????????????????????", "is_correct": False},
                    {"sequence": 30, "text": "EN: Only email aliases\nZH: ???????\nTH: ????????????????? alias", "is_correct": False},
                    {"sequence": 40, "text": "EN: Nothing, staff can decide later\nZH: ?????????????\nTH: ?????????????? ?????????????????????????", "is_correct": False},
                ],
            },
        ],
    },
    {
        "sequence": 65,
        "name": "Quiz 2 - Catalog, Requests, and Samples",
        "description": "Checkpoint quiz covering services, panels, request flow, sample handling, and run logic.",
        "completion_time": 10,
        "quiz_first_attempt_reward": 10,
        "questions": [
            {
                "sequence": 10,
                "question": "EN: In this system, what do panels primarily represent?\nZH: ??????Panel ???????\nTH: ????????? Panel ??????????????????????",
                "answers": [
                    {"sequence": 10, "text": "EN: What the customer orders as a grouped offering\nZH: ?????????\nTH: ??????????????????????????????", "is_correct": True},
                    {"sequence": 20, "text": "EN: A maintenance schedule\nZH: ????\nTH: ????????????????", "is_correct": False},
                    {"sequence": 30, "text": "EN: A portal password rule\nZH: Portal ????\nTH: ????????????????????", "is_correct": False},
                    {"sequence": 40, "text": "EN: A bank account\nZH: ????\nTH: ???????????", "is_correct": False},
                ],
            },
            {
                "sequence": 20,
                "question": "EN: When should a specimen be received into the system?\nZH: ???????????\nTH: ????????????????????????????????",
                "answers": [
                    {"sequence": 10, "text": "EN: After identity and condition checks are complete\nZH: ??????????\nTH: ????????????????????????????????????????????", "is_correct": True},
                    {"sequence": 20, "text": "EN: Before seeing the label\nZH: ??????\nTH: ??????????", "is_correct": False},
                    {"sequence": 30, "text": "EN: Only after report release\nZH: ???????\nTH: ?????????????????????????", "is_correct": False},
                    {"sequence": 40, "text": "EN: Only if AI is enabled\nZH: ???? AI ?\nTH: ????????????????? AI", "is_correct": False},
                ],
            },
            {
                "sequence": 30,
                "question": "EN: Why are dynamic forms linked to selected services or panels?\nZH: ??????????? service ? panel ???\nTH: ???????????????????????????????????????? service ???? panel ??????????",
                "answers": [
                    {"sequence": 10, "text": "EN: To collect mandatory case-specific information or consent\nZH: ???????????????\nTH: ?????????????????????????????????????????????????", "is_correct": True},
                    {"sequence": 20, "text": "EN: To replace patient records permanently\nZH: ??????????\nTH: ?????????????????????????", "is_correct": False},
                    {"sequence": 30, "text": "EN: To hide all report templates\nZH: ??????????\nTH: ?????????????????????????????", "is_correct": False},
                    {"sequence": 40, "text": "EN: To avoid sample barcodes\nZH: ????????\nTH: ?????????????????????????????????????", "is_correct": False},
                ],
            },
            {
                "sequence": 40,
                "question": "EN: For high-throughput departments, what should runs and plates represent?\nZH: ????????run ? plate ???????\nTH: ??????????????????????????? run ??? plate ??????????????",
                "answers": [
                    {"sequence": 10, "text": "EN: The real bench batch and processing order\nZH: ????????????\nTH: ???????????????????????????", "is_correct": True},
                    {"sequence": 20, "text": "EN: A decorative dashboard only\nZH: ????????\nTH: ???????????????????????", "is_correct": False},
                    {"sequence": 30, "text": "EN: A finance approval route\nZH: ??????\nTH: ????????????????????????", "is_correct": False},
                    {"sequence": 40, "text": "EN: A portal theme option\nZH: Portal ????\nTH: ?????????????????????", "is_correct": False},
                ],
            },
        ],
    },
    {
        "sequence": 95,
        "name": "Quiz 3 - Review, Governance, and Environment",
        "description": "Checkpoint quiz covering release rules, governance, calibration, sanitation, and evidence.",
        "completion_time": 10,
        "quiz_first_attempt_reward": 10,
        "questions": [
            {
                "sequence": 10,
                "question": "EN: What should portal users see?\nZH: Portal ??????????\nTH: ???????????????????????????????????",
                "answers": [
                    {"sequence": 10, "text": "EN: Only released and approved laboratory output\nZH: ???????????????\nTH: ??????????????????????????????????????????????????????", "is_correct": True},
                    {"sequence": 20, "text": "EN: Internal draft notes and unfinished review comments\nZH: ????????????\nTH: ????????????????????????????????????????????", "is_correct": False},
                    {"sequence": 30, "text": "EN: Hidden governance evidence only\nZH: ???????\nTH: ??????????????????????????", "is_correct": False},
                    {"sequence": 40, "text": "EN: Any database object\nZH: ???????\nTH: ???????????????????????", "is_correct": False},
                ],
            },
            {
                "sequence": 20,
                "question": "EN: When must Change Control be used?\nZH: ?????????? Change Control?\nTH: ????????????????? Change Control?",
                "answers": [
                    {"sequence": 10, "text": "EN: When meaning, scope, template, interface, or workflow changes\nZH: ????????????????????\nTH: ????????????? ?????? ??????? ??????????? ??????????????????????????", "is_correct": True},
                    {"sequence": 20, "text": "EN: Only when changing passwords\nZH: ???????\nTH: ???????????????????????", "is_correct": False},
                    {"sequence": 30, "text": "EN: Only during year-end closing\nZH: ???????\nTH: ??????????????????", "is_correct": False},
                    {"sequence": 40, "text": "EN: Never, if the manager agrees verbally\nZH: ??????????\nTH: ?????????? ????????????????????????????", "is_correct": False},
                ],
            },
            {
                "sequence": 30,
                "question": "EN: How should calibration be controlled in this operating model?\nZH: ????????????????\nTH: ??????????????????????? ????????????????????????????",
                "answers": [
                    {"sequence": 10, "text": "EN: Equipment stays in Maintenance; calibration discipline is enforced from the laboratory side\nZH: ????? Maintenance?????????????\nTH: ??????????????????????? Maintenance ??????????????????????????????????????????????", "is_correct": True},
                    {"sequence": 20, "text": "EN: Calibration should stay in paper binders only\nZH: ????????\nTH: ??????????????????????????????????????", "is_correct": False},
                    {"sequence": 30, "text": "EN: Portal users should decide calibration due dates\nZH: ? Portal ???????\nTH: ????????????????????????????????????????", "is_correct": False},
                    {"sequence": 40, "text": "EN: Calibration is optional if maintenance was done\nZH: ?????????\nTH: ??????????????????????????????????", "is_correct": False},
                ],
            },
            {
                "sequence": 40,
                "question": "EN: Why should sanitation and cleaning records live in the system?\nZH: ????????????????\nTH: ?????????????????????????????????????????????????????????",
                "answers": [
                    {"sequence": 10, "text": "EN: To support paperless evidence, overdue control, and escalation to risk/CAPA when needed\nZH: ??????????????????????/CAPA\nTH: ??????????????????????????? ???????????????? ???????????????????????????/CAPA ???????????", "is_correct": True},
                    {"sequence": 20, "text": "EN: Because the system forbids all room cleaning\nZH: ??????????\nTH: ????????????????????????????", "is_correct": False},
                    {"sequence": 30, "text": "EN: To replace maintenance completely\nZH: ??????????\nTH: ??????????? Maintenance ???????", "is_correct": False},
                    {"sequence": 40, "text": "EN: Only for decoration in audits\nZH: ????????\nTH: ???????????????????? audit ????????", "is_correct": False},
                ],
            },
        ],
    },
    {
        "sequence": 125,
        "name": "Final Quiz - Full Workflow Competency",
        "description": "Final competency check for end-to-end understanding of the iMyTest laboratory operating model.",
        "completion_time": 12,
        "quiz_first_attempt_reward": 15,
        "questions": [
            {
                "sequence": 10,
                "question": "EN: What is the best description of the relationship between Odoo Enterprise and the laboratory module?\nZH: Odoo ?????????????????????\nTH: ?????????????????????????????? Odoo Enterprise ??????????????????????????????????",
                "answers": [
                    {"sequence": 10, "text": "EN: Enterprise carries management-system functions; the laboratory module carries professional laboratory workflow\nZH: ????????????????????????\nTH: Enterprise ??????????????????????? ????????????????????????????????????????????????????????????????????", "is_correct": True},
                    {"sequence": 20, "text": "EN: They are unrelated systems\nZH: ??????\nTH: ???????????????????????????", "is_correct": False},
                    {"sequence": 30, "text": "EN: The laboratory module should replace all enterprise apps\nZH: ???????????????\nTH: ??????????????????????????????? Enterprise ???????", "is_correct": False},
                    {"sequence": 40, "text": "EN: Enterprise is only for website themes\nZH: ??????????\nTH: Enterprise ???????????????????", "is_correct": False},
                ],
            },
            {
                "sequence": 20,
                "question": "EN: Which statement best reflects correct paperless operation?\nZH: ?????????????????\nTH: ??????????????????????????????????????????????????????",
                "answers": [
                    {"sequence": 10, "text": "EN: Important records should live in the system or linked enterprise modules with traceable evidence\nZH: ???????????????????????????\nTH: ????????????????????????????????? Enterprise ???????????? ????????????????????????", "is_correct": True},
                    {"sequence": 20, "text": "EN: Staff can keep key evidence in personal notebooks if they are careful\nZH: ??????????????????\nTH: ????????????????????????????????????????????????????????", "is_correct": False},
                    {"sequence": 30, "text": "EN: Paperless means no approvals are needed\nZH: ???????????\nTH: ???????????????????????????????????????", "is_correct": False},
                    {"sequence": 40, "text": "EN: Paperless means portal users can edit final reports\nZH: ?????? Portal ?????????\nTH: ??????????????????????????????????????????????????", "is_correct": False},
                ],
            },
            {
                "sequence": 30,
                "question": "EN: Which combination best shows a healthy release decision?\nZH: ??????????????????\nTH: ??????????????????????????????????????????????????????????",
                "answers": [
                    {"sequence": 10, "text": "EN: Review completed, blockers cleared, evidence complete, approved template used\nZH: ?????????????????????\nTH: ????????????? ?????????????????? ?????????? ???????????????????????????", "is_correct": True},
                    {"sequence": 20, "text": "EN: Analyst is in a hurry so release can proceed\nZH: ??????????????\nTH: ??????????????? ??????????????", "is_correct": False},
                    {"sequence": 30, "text": "EN: AI interpretation exists, so manual review is not needed\nZH: ??? AI ???????????\nTH: ????? AI interpretation ?????????????????????", "is_correct": False},
                    {"sequence": 40, "text": "EN: Portal user requested urgent delivery\nZH: ?? Portal ????????????\nTH: ???????????????????????? ?????????????????", "is_correct": False},
                ],
            },
            {
                "sequence": 40,
                "question": "EN: What should a new employee do if they are unsure where to record an activity?\nZH: ????????????????????????\nTH: ????????????????????????????????????????????????? ?????????????",
                "answers": [
                    {"sequence": 10, "text": "EN: Check the manual/training, then use the governed system object instead of creating a private record elsewhere\nZH: ????/????????????????????????\nTH: ??????????/??????????? ?????????????????????????????????? ???????????????????????????????", "is_correct": True},
                    {"sequence": 20, "text": "EN: Always keep it only in Excel\nZH: ????? Excel\nTH: ???????????????? Excel ????", "is_correct": False},
                    {"sequence": 30, "text": "EN: Skip the record if the task seems small\nZH: ???????\nTH: ???????????????????????????", "is_correct": False},
                    {"sequence": 40, "text": "EN: Change the workflow directly without approval\nZH: ?????????\nTH: ??????????????????????????????????????", "is_correct": False},
                ],
            },
        ],
    },
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    assets = {}
    for token, info in IMAGE_FILES.items():
        file_path = SCREEN_DIR / info["file"]
        if not file_path.exists():
            raise FileNotFoundError(f"Missing screenshot for {token}: {file_path}")
        assets[token] = {"title": info["title"], "file": info["file"]}

    article_slides = [
        {
            "sequence": seq,
            "name": name,
            "description": desc,
            "slide_category": "article",
            "completion_time": 15,
            "html_content": page(name, desc, figure(token, name, name, name) + body),
        }
        for seq, name, desc, token, body in SLIDE_DEFS
    ]

    quiz_slides = [
        {
            "sequence": item["sequence"],
            "name": item["name"],
            "description": item["description"],
            "slide_category": "quiz",
            "completion_time": item.get("completion_time", 10),
            "quiz_first_attempt_reward": item.get("quiz_first_attempt_reward", 10),
            "questions": item["questions"],
        }
        for item in QUIZ_DEFS
    ]

    payload = {
        "user_manual_root_name": USER_MANUAL_ROOT_NAME,
        "article_root_name": ARTICLE_ROOT_NAME,
        "course_name": COURSE_NAME,
        "author_login": "mingxingma@gmail.com",
        "sections": SECTION_DEFS,
        "articles": ARTICLES,
        "slides": sorted(article_slides + quiz_slides, key=lambda slide: slide["sequence"]),
    }
    PAYLOAD_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    ASSET_PATH.write_text(json.dumps(assets, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"WROTE {PAYLOAD_PATH}")
    print(f"WROTE {ASSET_PATH}")


if __name__ == "__main__":
    main()
