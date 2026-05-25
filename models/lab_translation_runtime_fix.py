from odoo import api, models


MENU_TRANSLATIONS = {
    "laboratory_management.menu_lab_ai_interpretation_profile": {
        "th_TH": "โปรไฟล์การแปลผลด้วย AI",
        "zh_CN": "AI 解读配置"
    },
    "laboratory_management.menu_lab_ai_settings": {
        "th_TH": "การตั้งค่า AI",
        "zh_CN": "AI 设置"
    },
    "laboratory_management.menu_lab_analysis_bulk_review_wizard": {
        "th_TH": "ตรวจทานด้วยคนแบบกลุ่ม",
        "zh_CN": "批量人工审核"
    },
    "laboratory_management.menu_lab_analysis_queue": {
        "th_TH": "คิวการตรวจวิเคราะห์",
        "zh_CN": "检测队列"
    },
    "laboratory_management.menu_lab_assay_kit": {
        "th_TH": "ชุดน้ำยาตรวจ",
        "zh_CN": "检测试剂盒"
    },
    "laboratory_management.menu_lab_billing_reconciliation": {
        "th_TH": "กระทบยอดการเรียกเก็บเงิน",
        "zh_CN": "计费对账"
    },
    "laboratory_management.menu_lab_calibration_type": {
        "th_TH": "ประเภทการสอบเทียบ",
        "zh_CN": "校准类型"
    },
    "laboratory_management.menu_lab_change_control": {
        "th_TH": "การควบคุมการเปลี่ยนแปลง",
        "zh_CN": "变更控制"
    },
    "laboratory_management.menu_lab_clients_commercial": {
        "th_TH": "สัญญา พอร์ทัล และพาณิชย์",
        "zh_CN": "合同、门户与电商"
    },
    "laboratory_management.menu_lab_clients_people": {
        "th_TH": "ผู้ป่วย แพทย์ และสถาบัน",
        "zh_CN": "患者、医生与机构"
    },
    "laboratory_management.menu_lab_compliance_audit_report": {
        "th_TH": "รายงานตรวจประเมินความสอดคล้อง",
        "zh_CN": "合规审计报告"
    },
    "laboratory_management.menu_lab_compliance_snapshot": {
        "th_TH": "ภาพรวมความสอดคล้อง",
        "zh_CN": "合规快照"
    },
    "laboratory_management.menu_lab_config_catalog": {
        "th_TH": "แค็ตตาล็อกตรวจและแบบฟอร์มคำขอ",
        "zh_CN": "检测目录与申请表单"
    },
    "laboratory_management.menu_lab_config_catalog_rules": {
        "th_TH": "กฎแค็ตตาล็อกลูกค้า",
        "zh_CN": "客户目录规则"
    },
    "laboratory_management.menu_lab_config_commerce": {
        "th_TH": "พอร์ทัล พาณิชย์ และสัญญา",
        "zh_CN": "门户、电商与合同"
    },
    "laboratory_management.menu_lab_config_contract_prices": {
        "th_TH": "ราคาตามสัญญา",
        "zh_CN": "合同价格"
    },
    "laboratory_management.menu_lab_config_exception": {
        "th_TH": "ข้อยกเว้นขั้นสูงและ SLA",
        "zh_CN": "高级异常与 SLA"
    },
    "laboratory_management.menu_lab_config_integration": {
        "th_TH": "อินเทอร์เฟซ API และ HL7",
        "zh_CN": "接口、API 与 HL7"
    },
    "laboratory_management.menu_lab_config_inventory": {
        "th_TH": "เครื่องมือ น้ำยา และการจัดเก็บ",
        "zh_CN": "仪器、试剂与存储"
    },
    "laboratory_management.menu_lab_config_operations": {
        "th_TH": "ตั้งค่างานปฏิบัติการ",
        "zh_CN": "运营设置"
    },
    "laboratory_management.menu_lab_config_org": {
        "th_TH": "องค์กร ผู้ป่วย และแพทย์",
        "zh_CN": "组织、患者与医生"
    },
    "laboratory_management.menu_lab_config_pathology_synoptic": {
        "th_TH": "แม่แบบรายงานพยาธิวิทยาแบบมีโครงสร้าง",
        "zh_CN": "病理结构化模板"
    },
    "laboratory_management.menu_lab_config_templates": {
        "th_TH": "แม่แบบรายงาน การแปลผล และ AI",
        "zh_CN": "报告、解读与 AI 模板"
    },
    "laboratory_management.menu_lab_config_workflow": {
        "th_TH": "เวิร์กโฟลว์ SOP และกฎการออกรายงาน",
        "zh_CN": "工作流、SOP 与发布规则"
    },
    "laboratory_management.menu_lab_config_workflow_routes": {
        "th_TH": "เส้นทางเวิร์กโฟลว์",
        "zh_CN": "工作流路线"
    },
    "laboratory_management.menu_lab_custody_batch": {
        "th_TH": "ชุดส่งมอบ",
        "zh_CN": "交接批次"
    },
    "laboratory_management.menu_lab_custody_batch_line": {
        "th_TH": "รายการในชุดส่งมอบ",
        "zh_CN": "交接批次明细"
    },
    "laboratory_management.menu_lab_custody_batch_signoff": {
        "th_TH": "การลงนามส่งมอบ",
        "zh_CN": "交接签核"
    },
    "laboratory_management.menu_lab_custody_escalation_log": {
        "th_TH": "การยกระดับปัญหาการส่งมอบ",
        "zh_CN": "交接升级"
    },
    "laboratory_management.menu_lab_custody_exception_template": {
        "th_TH": "แม่แบบข้อยกเว้นการส่งมอบ",
        "zh_CN": "交接异常模板"
    },
    "laboratory_management.menu_lab_custody_investigation": {
        "th_TH": "การสอบสวนการส่งมอบ",
        "zh_CN": "交接调查"
    },
    "laboratory_management.menu_lab_custody_investigation_action": {
        "th_TH": "การดำเนินการสอบสวน",
        "zh_CN": "调查措施"
    },
    "laboratory_management.menu_lab_custody_receive_session": {
        "th_TH": "เซสชันรับตัวอย่าง",
        "zh_CN": "接收会话"
    },
    "laboratory_management.menu_lab_custody_sla_policy": {
        "th_TH": "นโยบาย SLA การส่งมอบ",
        "zh_CN": "交接 SLA 策略"
    },
    "laboratory_management.menu_lab_department_exception_template": {
        "th_TH": "แม่แบบข้อยกเว้น",
        "zh_CN": "异常模板"
    },
    "laboratory_management.menu_lab_department_queue_rule": {
        "th_TH": "กฎคิว",
        "zh_CN": "队列规则"
    },
    "laboratory_management.menu_lab_department_sop": {
        "th_TH": "SOP ของแผนก",
        "zh_CN": "科室 SOP"
    },
    "laboratory_management.menu_lab_department_sop_version": {
        "th_TH": "เวอร์ชัน SOP",
        "zh_CN": "SOP 版本"
    },
    "laboratory_management.menu_lab_department_type": {
        "th_TH": "แผนก",
        "zh_CN": "科室"
    },
    "laboratory_management.menu_lab_department_workbench": {
        "th_TH": "คิวของแผนก",
        "zh_CN": "科室队列"
    },
    "laboratory_management.menu_lab_disposal_record": {
        "th_TH": "บันทึกการกำจัด",
        "zh_CN": "处置记录"
    },
    "laboratory_management.menu_lab_dynamic_form": {
        "th_TH": "แบบฟอร์มคำขอ",
        "zh_CN": "申请表单"
    },
    "laboratory_management.menu_lab_ecommerce_products": {
        "th_TH": "สินค้าบริการตรวจ",
        "zh_CN": "服务商品"
    },
    "laboratory_management.menu_lab_eqa_closure_report": {
        "th_TH": "รายงานปิดรอบ EQA",
        "zh_CN": "室间质评闭环报告"
    },
    "laboratory_management.menu_lab_eqa_round": {
        "th_TH": "รอบ EQA",
        "zh_CN": "室间质评轮次"
    },
    "laboratory_management.menu_lab_eqa_scheme": {
        "th_TH": "แผน EQA",
        "zh_CN": "室间质评计划"
    },
    "laboratory_management.menu_lab_governance_evidence": {
        "th_TH": "หลักฐานอิเล็กทรอนิกส์",
        "zh_CN": "电子证据"
    },
    "laboratory_management.menu_lab_governance_workbench": {
        "th_TH": "โต๊ะทำงานกำกับดูแล",
        "zh_CN": "治理工作台"
    },
    "laboratory_management.menu_lab_hl7_template": {
        "th_TH": "แม่แบบ HL7",
        "zh_CN": "HL7 模板"
    },
    "laboratory_management.menu_lab_import_job": {
        "th_TH": "งานนำเข้า",
        "zh_CN": "导入任务"
    },
    "laboratory_management.menu_lab_instrument": {
        "th_TH": "เครื่องมือ",
        "zh_CN": "仪器设备"
    },
    "laboratory_management.menu_lab_instrument_calibration": {
        "th_TH": "บันทึกการสอบเทียบ",
        "zh_CN": "校准记录"
    },
    "laboratory_management.menu_lab_instrument_result_import": {
        "th_TH": "นำเข้าผลจากเครื่องมือ",
        "zh_CN": "导入仪器结果"
    },
    "laboratory_management.menu_lab_interface_analytics_report": {
        "th_TH": "การวิเคราะห์อินเทอร์เฟซ",
        "zh_CN": "接口分析"
    },
    "laboratory_management.menu_lab_interface_audit_log": {
        "th_TH": "บันทึกตรวจสอบอินเทอร์เฟซ",
        "zh_CN": "接口审计日志"
    },
    "laboratory_management.menu_lab_interface_endpoint": {
        "th_TH": "จุดเชื่อมต่ออินเทอร์เฟซ",
        "zh_CN": "接口端点"
    },
    "laboratory_management.menu_lab_interface_job": {
        "th_TH": "งานอินเทอร์เฟซ",
        "zh_CN": "接口任务"
    },
    "laboratory_management.menu_lab_interface_mapping_profile": {
        "th_TH": "โปรไฟล์การแมป",
        "zh_CN": "映射配置"
    },
    "laboratory_management.menu_lab_interface_reconciliation_report": {
        "th_TH": "การกระทบยอดอินเทอร์เฟซ",
        "zh_CN": "接口对账"
    },
    "laboratory_management.menu_lab_interface_replay_batch": {
        "th_TH": "เล่นซ้ำอินเทอร์เฟซ",
        "zh_CN": "接口重放"
    },
    "laboratory_management.menu_lab_interpretation_profile": {
        "th_TH": "แม่แบบการแปลผล",
        "zh_CN": "解读模板"
    },
    "laboratory_management.menu_lab_kpi_dashboard": {
        "th_TH": "แดชบอร์ด KPI",
        "zh_CN": "KPI 仪表板"
    },
    "laboratory_management.menu_lab_manual_review_digest_config": {
        "th_TH": "สรุปการตรวจทานด้วยคน",
        "zh_CN": "人工审核摘要"
    },
    "laboratory_management.menu_lab_manual_review_queue": {
        "th_TH": "คิวตรวจทานด้วยคน",
        "zh_CN": "人工审核队列"
    },
    "laboratory_management.menu_lab_manual_review_report_wizard": {
        "th_TH": "รายงานการตรวจทานด้วยคน",
        "zh_CN": "人工审核报告"
    },
    "laboratory_management.menu_lab_master_data_root": {
        "th_TH": "ข้อมูลอ้างอิง",
        "zh_CN": "基础数据"
    },
    "laboratory_management.menu_lab_medical_waste_batch": {
        "th_TH": "ขยะทางการแพทย์",
        "zh_CN": "医疗废弃物"
    },
    "laboratory_management.menu_lab_method_validation": {
        "th_TH": "การตรวจสอบความใช้ได้ของวิธี",
        "zh_CN": "方法学验证"
    },
    "laboratory_management.menu_lab_my_manual_review_queue": {
        "th_TH": "งานตรวจทานของฉัน",
        "zh_CN": "我的人工审核"
    },
    "laboratory_management.menu_lab_nonconformance": {
        "th_TH": "ความไม่สอดคล้อง / CAPA",
        "zh_CN": "不符合项 / CAPA"
    },
    "laboratory_management.menu_lab_ops_accession": {
        "th_TH": "ตัวอย่าง เพลต และรอบงาน",
        "zh_CN": "标本、孔板与运行"
    },
    "laboratory_management.menu_lab_ops_billing": {
        "th_TH": "การเรียกเก็บเงินและคำสั่งซื้อ",
        "zh_CN": "计费与订单"
    },
    "laboratory_management.menu_lab_ops_connectivity": {
        "th_TH": "การนำเข้าและอินเทอร์เฟซ",
        "zh_CN": "导入与接口"
    },
    "laboratory_management.menu_lab_ops_custody": {
        "th_TH": "การส่งมอบและโลจิสติกส์",
        "zh_CN": "交接与物流"
    },
    "laboratory_management.menu_lab_ops_frontdesk": {
        "th_TH": "งานรับหน้าและคำขอ",
        "zh_CN": "前台与申请"
    },
    "laboratory_management.menu_lab_ops_runs": {
        "th_TH": "รอบงานและแผ่นตัวอย่าง",
        "zh_CN": "运行与样本表"
    },
    "laboratory_management.menu_lab_ops_specialty": {
        "th_TH": "การตรวจเฉพาะทางและส่งต่อ",
        "zh_CN": "专项与委外检测"
    },
    "laboratory_management.menu_lab_ops_workbench": {
        "th_TH": "รายการงานและงาน",
        "zh_CN": "工作清单与任务"
    },
    "laboratory_management.menu_lab_pathology_case": {
        "th_TH": "เคสพยาธิวิทยา",
        "zh_CN": "病理病例"
    },
    "laboratory_management.menu_lab_pathology_image": {
        "th_TH": "ภาพพยาธิวิทยา",
        "zh_CN": "病理图像"
    },
    "laboratory_management.menu_lab_pathology_slide": {
        "th_TH": "สไลด์พยาธิวิทยา",
        "zh_CN": "病理切片"
    },
    "laboratory_management.menu_lab_pathology_specimen": {
        "th_TH": "สิ่งส่งตรวจพยาธิวิทยา",
        "zh_CN": "病理标本"
    },
    "laboratory_management.menu_lab_patient": {
        "th_TH": "ผู้ป่วย",
        "zh_CN": "患者"
    },
    "laboratory_management.menu_lab_permission_audit_repair": {
        "th_TH": "การแก้ไขสิทธิ์",
        "zh_CN": "权限修复"
    },
    "laboratory_management.menu_lab_permission_audit_snapshot": {
        "th_TH": "การตรวจสอบสิทธิ์",
        "zh_CN": "权限审计"
    },
    "laboratory_management.menu_lab_permission_audit_wizard": {
        "th_TH": "เรียกใช้การตรวจสอบสิทธิ์",
        "zh_CN": "执行权限审计"
    },
    "laboratory_management.menu_lab_permission_matrix": {
        "th_TH": "เมทริกซ์สิทธิ์ตามบทบาท",
        "zh_CN": "角色权限矩阵"
    },
    "laboratory_management.menu_lab_personnel_matrix_run": {
        "th_TH": "เมทริกซ์บุคลากร",
        "zh_CN": "人员矩阵"
    },
    "laboratory_management.menu_lab_personnel_matrix_run_line": {
        "th_TH": "รายการเมทริกซ์บุคลากร",
        "zh_CN": "人员矩阵明细"
    },
    "laboratory_management.menu_lab_physician_contact": {
        "th_TH": "แพทย์",
        "zh_CN": "医生"
    },
    "laboratory_management.menu_lab_physician_department": {
        "th_TH": "แผนกของแพทย์",
        "zh_CN": "医生科室"
    },
    "laboratory_management.menu_lab_plate_batch": {
        "th_TH": "ชุดเพลต",
        "zh_CN": "孔板批次"
    },
    "laboratory_management.menu_lab_plate_batch_line": {
        "th_TH": "รายการหลุมเพลต",
        "zh_CN": "孔位明细"
    },
    "laboratory_management.menu_lab_priority_type": {
        "th_TH": "ลำดับความสำคัญ",
        "zh_CN": "优先级"
    },
    "laboratory_management.menu_lab_profile": {
        "th_TH": "แผงรายการตรวจ",
        "zh_CN": "检测组合"
    },
    "laboratory_management.menu_lab_qc_daily_snapshot": {
        "th_TH": "ภาพรวม QC รายวัน",
        "zh_CN": "质控每日快照"
    },
    "laboratory_management.menu_lab_qc_material": {
        "th_TH": "วัสดุ QC",
        "zh_CN": "质控品"
    },
    "laboratory_management.menu_lab_qc_material_batch_wizard": {
        "th_TH": "สร้างวัสดุควบคุมคุณภาพเป็นชุด",
        "zh_CN": "批量创建质控品"
    },
    "laboratory_management.menu_lab_qc_rule_library": {
        "th_TH": "คลังกฎ QC",
        "zh_CN": "质控规则库"
    },
    "laboratory_management.menu_lab_qc_run": {
        "th_TH": "การรัน QC",
        "zh_CN": "质控运行"
    },
    "laboratory_management.menu_lab_qc_trend_profile": {
        "th_TH": "โปรไฟล์แนวโน้ม QC",
        "zh_CN": "质控趋势配置"
    },
    "laboratory_management.menu_lab_qc_trend_snapshot": {
        "th_TH": "ภาพรวมแนวโน้ม QC",
        "zh_CN": "质控趋势快照"
    },
    "laboratory_management.menu_lab_quality_audit": {
        "th_TH": "การตรวจประเมินภายใน",
        "zh_CN": "内部审核"
    },
    "laboratory_management.menu_lab_quality_compliance": {
        "th_TH": "ความเสี่ยง CAPA และความไม่สอดคล้อง",
        "zh_CN": "风险、CAPA 与不符合项"
    },
    "laboratory_management.menu_lab_quality_exception_hub": {
        "th_TH": "ศูนย์ข้อยกเว้น",
        "zh_CN": "异常中心"
    },
    "laboratory_management.menu_lab_quality_governance": {
        "th_TH": "การกำกับดูแล",
        "zh_CN": "治理"
    },
    "laboratory_management.menu_lab_quality_kpi": {
        "th_TH": "ภาพรวม KPI และแนวโน้ม",
        "zh_CN": "KPI 与趋势快照"
    },
    "laboratory_management.menu_lab_quality_people": {
        "th_TH": "บุคลากร การฝึกอบรม และ KPI",
        "zh_CN": "人员、培训与 KPI"
    },
    "laboratory_management.menu_lab_quality_perm_audit": {
        "th_TH": "การตรวจประเมิน หลักฐาน และอินเทอร์เฟซ",
        "zh_CN": "审计、证据与接口"
    },
    "laboratory_management.menu_lab_quality_program": {
        "th_TH": "แผนคุณภาพ",
        "zh_CN": "质量计划"
    },
    "laboratory_management.menu_lab_quality_publication": {
        "th_TH": "รายงานและการติดตามย้อนกลับ",
        "zh_CN": "报告与追溯"
    },
    "laboratory_management.menu_lab_quality_qc": {
        "th_TH": "QC และ EQA",
        "zh_CN": "室内质控与室间质评"
    },
    "laboratory_management.menu_lab_quality_sanitation": {
        "th_TH": "อุปกรณ์ สิ่งแวดล้อม และสุขาภิบาล",
        "zh_CN": "设备、环境与清洁消毒"
    },
    "laboratory_management.menu_lab_quality_training": {
        "th_TH": "เซสชันฝึกอบรม",
        "zh_CN": "培训课程"
    },
    "laboratory_management.menu_lab_quality_validation": {
        "th_TH": "การตรวจสอบความใช้ได้ ตรวจซ้ำ และทบทวน AI",
        "zh_CN": "验证、复检与 AI 审核"
    },
    "laboratory_management.menu_lab_quality_verification": {
        "th_TH": "ตรวจทานและออกรายงาน",
        "zh_CN": "审核与发布"
    },
    "laboratory_management.menu_lab_reagent_lot": {
        "th_TH": "ล็อตน้ำยา",
        "zh_CN": "试剂批号"
    },
    "laboratory_management.menu_lab_reagent_usage": {
        "th_TH": "การใช้น้ำยา",
        "zh_CN": "试剂使用"
    },
    "laboratory_management.menu_lab_referral_lab": {
        "th_TH": "ห้องปฏิบัติการส่งต่อ",
        "zh_CN": "委外实验室"
    },
    "laboratory_management.menu_lab_referral_order": {
        "th_TH": "คำสั่งส่งตรวจภายนอก",
        "zh_CN": "委外订单"
    },
    "laboratory_management.menu_lab_release_blocker": {
        "th_TH": "ตัวบล็อกก่อนออกรายงาน",
        "zh_CN": "发布阻断项"
    },
    "laboratory_management.menu_lab_report_ack_signature": {
        "th_TH": "ลายเซ็นรับทราบ",
        "zh_CN": "确认签名"
    },
    "laboratory_management.menu_lab_report_dispatch": {
        "th_TH": "การส่งรายงาน",
        "zh_CN": "报告发送"
    },
    "laboratory_management.menu_lab_report_dispatch_unacked": {
        "th_TH": "การส่งที่ยังไม่รับทราบ",
        "zh_CN": "未确认发送"
    },
    "laboratory_management.menu_lab_report_email_template": {
        "th_TH": "แม่แบบอีเมลรายงาน",
        "zh_CN": "报告邮件模板"
    },
    "laboratory_management.menu_lab_report_template": {
        "th_TH": "แม่แบบรายงาน",
        "zh_CN": "报告模板"
    },
    "laboratory_management.menu_lab_request_dynamic_form_response": {
        "th_TH": "คำตอบแบบฟอร์ม",
        "zh_CN": "表单答复"
    },
    "laboratory_management.menu_lab_request_invoice": {
        "th_TH": "ใบแจ้งหนี้คำขอ",
        "zh_CN": "申请发票"
    },
    "laboratory_management.menu_lab_request_invoice_overdue": {
        "th_TH": "ใบแจ้งหนี้ค้างชำระ",
        "zh_CN": "逾期发票"
    },
    "laboratory_management.menu_lab_request_payment": {
        "th_TH": "การชำระเงินของคำขอ",
        "zh_CN": "申请付款"
    },
    "laboratory_management.menu_lab_request_refund": {
        "th_TH": "การคืนเงินของคำขอ",
        "zh_CN": "申请退款"
    },
    "laboratory_management.menu_lab_request_type": {
        "th_TH": "ประเภทคำขอ",
        "zh_CN": "申请类型"
    },
    "laboratory_management.menu_lab_result_import": {
        "th_TH": "นำเข้าผลด้วยมือ",
        "zh_CN": "导入人工结果"
    },
    "laboratory_management.menu_lab_result_unit": {
        "th_TH": "หน่วยผลตรวจ",
        "zh_CN": "结果单位"
    },
    "laboratory_management.menu_lab_retest_analytics_report": {
        "th_TH": "การวิเคราะห์การตรวจซ้ำ",
        "zh_CN": "复检分析"
    },
    "laboratory_management.menu_lab_retest_policy": {
        "th_TH": "นโยบายการตรวจซ้ำ",
        "zh_CN": "复检策略"
    },
    "laboratory_management.menu_lab_review_reason_template": {
        "th_TH": "แม่แบบเหตุผลการตรวจทาน",
        "zh_CN": "审核原因模板"
    },
    "laboratory_management.menu_lab_risk_register": {
        "th_TH": "ทะเบียนความเสี่ยง",
        "zh_CN": "风险登记"
    },
    "laboratory_management.menu_lab_risk_type": {
        "th_TH": "ประเภทความเสี่ยง",
        "zh_CN": "风险类型"
    },
    "laboratory_management.menu_lab_sample": {
        "th_TH": "ตัวอย่าง / การรับเข้า",
        "zh_CN": "标本 / 接收"
    },
    "laboratory_management.menu_lab_sample_ai_interpretation": {
        "th_TH": "การแปลผลด้วย AI",
        "zh_CN": "AI 解读"
    },
    "laboratory_management.menu_lab_sample_ai_pending_review": {
        "th_TH": "AI รอตรวจทาน",
        "zh_CN": "AI 待审核"
    },
    "laboratory_management.menu_lab_sample_receive": {
        "th_TH": "รับตัวอย่าง",
        "zh_CN": "接收样本"
    },
    "laboratory_management.menu_lab_sample_to_verify": {
        "th_TH": "ผลรอตรวจสอบ",
        "zh_CN": "待审核结果"
    },
    "laboratory_management.menu_lab_sample_type": {
        "th_TH": "ประเภทตัวอย่าง",
        "zh_CN": "标本类型"
    },
    "laboratory_management.menu_lab_sanitation_agent": {
        "th_TH": "สารทำความสะอาด/ฆ่าเชื้อ",
        "zh_CN": "清洁消毒剂"
    },
    "laboratory_management.menu_lab_sanitation_agent_lot": {
        "th_TH": "ล็อตสารทำความสะอาด/ฆ่าเชื้อ",
        "zh_CN": "清洁消毒剂批号"
    },
    "laboratory_management.menu_lab_sanitation_area": {
        "th_TH": "พื้นที่สุขาภิบาล",
        "zh_CN": "清洁消毒区域"
    },
    "laboratory_management.menu_lab_sanitation_area_type": {
        "th_TH": "ประเภทพื้นที่สุขาภิบาล",
        "zh_CN": "清洁消毒区域类型"
    },
    "laboratory_management.menu_lab_sanitation_log": {
        "th_TH": "บันทึกสุขาภิบาล",
        "zh_CN": "清洁消毒记录"
    },
    "laboratory_management.menu_lab_sanitation_plan": {
        "th_TH": "แผนสุขาภิบาล",
        "zh_CN": "清洁消毒计划"
    },
    "laboratory_management.menu_lab_sanitation_type": {
        "th_TH": "ประเภทสุขาภิบาล",
        "zh_CN": "清洁消毒类型"
    },
    "laboratory_management.menu_lab_service": {
        "th_TH": "รายการตรวจวิเคราะห์",
        "zh_CN": "检测项目"
    },
    "laboratory_management.menu_lab_service_authorization": {
        "th_TH": "การอนุญาตรายการตรวจ",
        "zh_CN": "项目授权"
    },
    "laboratory_management.menu_lab_sop_branch_rule": {
        "th_TH": "กฎสาขา SOP",
        "zh_CN": "SOP 分支规则"
    },
    "laboratory_management.menu_lab_sop_branch_run": {
        "th_TH": "การรันสาขา SOP",
        "zh_CN": "SOP 分支运行"
    },
    "laboratory_management.menu_lab_sop_decision_threshold_profile": {
        "th_TH": "เกณฑ์การตัดสินใจ",
        "zh_CN": "决策阈值"
    },
    "laboratory_management.menu_lab_sop_exception_decision": {
        "th_TH": "การตัดสินใจข้อยกเว้น",
        "zh_CN": "异常决策"
    },
    "laboratory_management.menu_lab_sop_exception_decision_run": {
        "th_TH": "การประมวลผลการตัดสินใจ",
        "zh_CN": "决策运行"
    },
    "laboratory_management.menu_lab_sop_execution": {
        "th_TH": "การปฏิบัติตาม SOP",
        "zh_CN": "SOP 执行"
    },
    "laboratory_management.menu_lab_sop_execution_dashboard": {
        "th_TH": "แดชบอร์ด SOP",
        "zh_CN": "SOP 仪表板"
    },
    "laboratory_management.menu_lab_sop_execution_event": {
        "th_TH": "เหตุการณ์ SOP",
        "zh_CN": "SOP 事件"
    },
    "laboratory_management.menu_lab_sop_retest_strategy": {
        "th_TH": "กลยุทธ์การตรวจซ้ำ",
        "zh_CN": "复检方案"
    },
    "laboratory_management.menu_lab_sop_workflow_profile": {
        "th_TH": "โปรไฟล์เวิร์กโฟลว์",
        "zh_CN": "工作流配置"
    },
    "laboratory_management.menu_lab_storage_bulk_operation": {
        "th_TH": "การดำเนินการจัดเก็บแบบกลุ่ม",
        "zh_CN": "批量存储操作"
    },
    "laboratory_management.menu_lab_storage_event": {
        "th_TH": "เหตุการณ์การจัดเก็บ",
        "zh_CN": "存储事件"
    },
    "laboratory_management.menu_lab_storage_location": {
        "th_TH": "ตำแหน่งจัดเก็บ",
        "zh_CN": "存储位置"
    },
    "laboratory_management.menu_lab_storage_overdue": {
        "th_TH": "การจัดเก็บเกินกำหนด",
        "zh_CN": "逾期存储"
    },
    "laboratory_management.menu_lab_storage_queue": {
        "th_TH": "คิวจัดเก็บ",
        "zh_CN": "存储队列"
    },
    "laboratory_management.menu_lab_task_board": {
        "th_TH": "กระดานงาน",
        "zh_CN": "任务看板"
    },
    "laboratory_management.menu_lab_task_sla_policy": {
        "th_TH": "นโยบาย SLA ของงาน",
        "zh_CN": "任务 SLA 策略"
    },
    "laboratory_management.menu_lab_test_request": {
        "th_TH": "คำขอตรวจ",
        "zh_CN": "检验申请"
    },
    "laboratory_management.menu_lab_test_request_quote": {
        "th_TH": "คำขอรอเสนอราคา",
        "zh_CN": "待报价申请"
    },
    "laboratory_management.menu_lab_test_request_quote_revision": {
        "th_TH": "การแก้ไขใบเสนอราคา",
        "zh_CN": "报价修订"
    },
    "laboratory_management.menu_lab_test_request_triage": {
        "th_TH": "คำขอรอคัดแยก",
        "zh_CN": "待分诊申请"
    },
    "laboratory_management.menu_lab_training_authorization_template": {
        "th_TH": "แม่แบบการอนุญาตฝึกอบรม",
        "zh_CN": "培训授权模板"
    },
    "laboratory_management.menu_lab_waste_treatment_method": {
        "th_TH": "วิธีจัดการขยะ",
        "zh_CN": "废弃物处理方法"
    },
    "laboratory_management.menu_lab_waste_type": {
        "th_TH": "ประเภทขยะ",
        "zh_CN": "废弃物类型"
    },
    "laboratory_management.menu_lab_workbench": {
        "th_TH": "ภาพรวมโต๊ะทำงาน",
        "zh_CN": "工作台快照"
    },
    "laboratory_management.menu_lab_workbench_rule_runs": {
        "th_TH": "การรันกฎโต๊ะทำงาน",
        "zh_CN": "工作台规则运行"
    },
    "laboratory_management.menu_lab_worksheet": {
        "th_TH": "แผ่นงาน",
        "zh_CN": "工作表"
    },
    "laboratory_management.menu_lab_workstation_assignment_rule": {
        "th_TH": "กฎมอบหมายโต๊ะทำงาน",
        "zh_CN": "工作台分配规则"
    },
    "laboratory_management.menu_lab_workstation_my_workbench": {
        "th_TH": "งานและคิวของฉัน",
        "zh_CN": "我的任务与队列"
    },
    "laboratory_management.menu_lab_workstation_role_profile": {
        "th_TH": "โปรไฟล์บทบาทโต๊ะทำงาน",
        "zh_CN": "工作台角色配置"
    },
    "laboratory_management.menu_lab_workstation_task": {
        "th_TH": "งานสถานีงาน",
        "zh_CN": "工作站任务"
    },
    "laboratory_management.menu_laboratory_clients": {
        "th_TH": "ลูกค้าและพอร์ทัล",
        "zh_CN": "客户与门户"
    },
    "laboratory_management.menu_laboratory_config": {
        "th_TH": "การตั้งค่า",
        "zh_CN": "设置"
    },
    "laboratory_management.menu_laboratory_control_center": {
        "th_TH": "ศูนย์ควบคุม",
        "zh_CN": "控制中心"
    },
    "laboratory_management.menu_laboratory_operations": {
        "th_TH": "งานประจำวัน",
        "zh_CN": "日常工作"
    },
    "laboratory_management.menu_laboratory_pathology": {
        "th_TH": "พยาธิวิทยา",
        "zh_CN": "病理"
    },
    "laboratory_management.menu_laboratory_quality": {
        "th_TH": "คุณภาพและความสอดคล้อง",
        "zh_CN": "质量与合规"
    },
    "laboratory_management.menu_laboratory_root": {
        "th_TH": "ห้องปฏิบัติการ",
        "zh_CN": "实验室"
    }
}

CONTROL_CENTER_FIELD_TRANSLATIONS = {
    "analysis_manual_review_count": {
        "en_US": "Manual Review Items",
        "th_TH": "รายการทบทวนด้วยคน",
        "zh_CN": "人工审核项目"
    },
    "change_open_count": {
        "en_US": "Open Changes",
        "th_TH": "การเปลี่ยนแปลงที่เปิดอยู่",
        "zh_CN": "未关闭变更"
    },
    "change_ready_count": {
        "en_US": "Changes Ready",
        "th_TH": "การเปลี่ยนแปลงที่พร้อมตรวจ",
        "zh_CN": "待确认变更"
    },
    "my_activity_count": {
        "en_US": "My Activities",
        "th_TH": "กิจกรรมของฉัน",
        "zh_CN": "我的活动"
    },
    "my_activity_overdue_count": {
        "en_US": "My Overdue Activities",
        "th_TH": "กิจกรรมเกินกำหนดของฉัน",
        "zh_CN": "我的逾期活动"
    },
    "nonconformance_open_count": {
        "en_US": "Open Nonconformances",
        "th_TH": "ความไม่สอดคล้องที่เปิดอยู่",
        "zh_CN": "未关闭不符合项"
    },
    "qc_reject_recent_count": {
        "en_US": "Recent QC Rejects",
        "th_TH": "QC ไม่ผ่านล่าสุด",
        "zh_CN": "近期质控拒绝"
    },
    "release_gate_blocker_count": {
        "en_US": "Release Gate Blockers",
        "th_TH": "ตัวบล็อกด่านออกรายงาน",
        "zh_CN": "发布关口阻断项"
    },
    "report_unacked_count": {
        "en_US": "Unacknowledged Reports",
        "th_TH": "รายงานที่ยังไม่รับทราบ",
        "zh_CN": "未确认报告"
    },
    "request_approved_count": {
        "en_US": "Approved Requests",
        "th_TH": "คำขอที่อนุมัติแล้ว",
        "zh_CN": "已批准申请"
    },
    "request_draft_count": {
        "en_US": "Draft Requests",
        "th_TH": "คำขอฉบับร่าง",
        "zh_CN": "草稿申请"
    },
    "request_quote_count": {
        "en_US": "Quote Requests",
        "th_TH": "คำขอใบเสนอราคา",
        "zh_CN": "报价申请"
    },
    "request_triage_count": {
        "en_US": "Triage Requests",
        "th_TH": "คำขอคัดแยก",
        "zh_CN": "分诊申请"
    },
    "risk_high_count": {
        "en_US": "High Risks",
        "th_TH": "ความเสี่ยงสูง",
        "zh_CN": "高风险"
    },
    "risk_open_count": {
        "en_US": "Open Risks",
        "th_TH": "ความเสี่ยงที่เปิดอยู่",
        "zh_CN": "未关闭风险"
    },
    "sample_in_progress_count": {
        "en_US": "In-Progress Samples",
        "th_TH": "ตัวอย่างที่กำลังดำเนินการ",
        "zh_CN": "进行中标本"
    },
    "sample_overdue_count": {
        "en_US": "Overdue Samples",
        "th_TH": "ตัวอย่างเกินกำหนด",
        "zh_CN": "逾期标本"
    },
    "sample_received_count": {
        "en_US": "Received Samples",
        "th_TH": "ตัวอย่างที่รับแล้ว",
        "zh_CN": "已接收标本"
    },
    "sample_to_verify_count": {
        "en_US": "Results to Verify",
        "th_TH": "ผลรอตรวจสอบ",
        "zh_CN": "待审核结果"
    },
    "task_open_count": {
        "en_US": "Open Tasks",
        "th_TH": "งานที่เปิดอยู่",
        "zh_CN": "未完成任务"
    },
    "waste_open_count": {
        "en_US": "Open Waste Batches",
        "th_TH": "ชุดขยะที่เปิดอยู่",
        "zh_CN": "未关闭废弃物批次"
    },
    "waste_overdue_count": {
        "en_US": "Overdue Waste Batches",
        "th_TH": "ชุดขยะเกินกำหนด",
        "zh_CN": "逾期废弃物批次"
    }
}


class LabTranslationRuntimeFix(models.AbstractModel):
    _name = "lab.translation.runtime.fix"
    _description = "Laboratory Translation Runtime Fix"

    @api.model
    def apply_menu_translations(self):
        self._refresh_application_icon()
        self._apply_control_center_field_translations()
        for xmlid, values in MENU_TRANSLATIONS.items():
            menu = self.env.ref(xmlid, raise_if_not_found=False)
            if not menu:
                continue
            for lang, translated_name in values.items():
                menu.with_context(lang=lang).write({"name": translated_name})
        return True

    def _refresh_application_icon(self):
        menu = self.env.ref("laboratory_management.menu_laboratory_root", raise_if_not_found=False)
        if menu:
            menu.sudo().write({"web_icon": "laboratory_management,static/description/icon.png"})

    def _apply_control_center_field_translations(self):
        field_model = self.env["ir.model.fields"].sudo()
        for field_name, values in CONTROL_CENTER_FIELD_TRANSLATIONS.items():
            field = field_model.search([
                ("model", "=", "lab.control.center.wizard"),
                ("name", "=", field_name),
            ], limit=1)
            if not field:
                continue
            for lang, label in values.items():
                field.with_context(lang=lang).write({"field_description": label})
        return True
