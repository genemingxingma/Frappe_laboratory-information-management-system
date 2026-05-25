# ISO 15189 Mapping for Odoo 19 Enterprise + iMyTest LIMS

## EN

### Goal

Use `Odoo 19 Enterprise` as the laboratory management platform and `laboratory_management` as the laboratory-professional layer, so the combined system can support an ISO 15189-oriented operating model.

### Design Principle

- Odoo Enterprise manages enterprise control, collaboration, and electronic records.
- LIMS manages laboratory-specific workflow, specimen lifecycle, analytical control, release rules, and report logic.
- Do not use `PLM/ECO` as the main change-control shell.
- Use laboratory-native governance objects inside LIMS and link them to Odoo modules where useful.

### Recommended Odoo Enterprise Modules

Use directly:

- `Documents`
- `Knowledge`
- `Sign`
- `Approvals`
- `Maintenance`
- `Employees`
- `Certifications`
- `Helpdesk`
- `Project`
- `Spreadsheet / BI`

### Functional Allocation

| ISO-oriented area | Odoo Enterprise role | LIMS role | Status |
|---|---|---|---|
| Controlled documents / SOPs | Documents, Knowledge, Sign | SOP linkage and release-gate references | Partially implemented |
| Change control | Approvals, Documents, Sign | `lab.change.control`, effectiveness gate, evidence bundle | Implemented foundation |
| Personnel competency / authorization | Employees, Certifications | `lab.service.authorization`, training and release checks | Implemented foundation |
| Equipment maintenance | Maintenance | lab instrument extension, calibration, run blocking | Implemented foundation |
| Calibration traceability | Documents for certificates | calibration records, due warning, overdue blocking | Implemented foundation |
| Pre-analytical workflow | N/A | requests, specimen grouping, patient and physician master data | Implemented |
| Analytical workflow | N/A | analysis, worksheet, plate, run, reagent lot, QC | Implemented foundation |
| Post-analytical workflow | Discuss/Chatter optional | technical review, medical review, report release, portal | Implemented |
| Nonconformance / CAPA | Helpdesk/Project optional | `lab.nonconformance`, linked governance flow | Implemented foundation |
| Risk management | Project optional | `lab.risk.register` | Implemented foundation |
| Medical waste | N/A | `lab.medical.waste.batch` | Implemented foundation |
| Referral laboratory management | Contacts optional | referral lab and referral order workflow | Implemented foundation |
| EQA / PT | Spreadsheet reporting optional | EQA schemes, rounds, closure, compliance | Implemented foundation |
| Method validation | Documents for evidence | `lab.method.validation` | Implemented foundation |
| Management review KPIs | Spreadsheet / BI | KPI snapshots, compliance snapshots | Partially implemented |

### What Is Already Strong Enough

- request, sample, analysis, review, release, portal core workflow
- pathology baseline workflow
- QC and EQA baseline workflow
- change control, governance evidence, risk, waste, calibration baseline
- referral workflow baseline
- API layer for external integration

### What Still Needs Hardening for a Stronger ISO 15189 Readiness Position

1. Documents / Sign / Approvals direct linkage
- automatic reference picking instead of manual references
- approval object creation directly from change control
- sign request creation directly from governed workflows

2. Quality statistics depth
- Westgard rule library depth
- trend charting and outlier review dashboard
- EQA closure pack automation

3. Management review automation
- monthly and quarterly management review packs
- exception, CAPA, risk, waste, TAT, QC, EQA, referral KPI synthesis

4. Interface validation pack
- interface qualification and change history
- traceable interface test cases
- message validation evidence pack

5. Pathology depth
- richer synoptic template library
- amendment / addendum
- image-driven review workflow

### Conclusion

Yes: by linking Odoo Enterprise modules with the LIMS module, the platform can cover nearly all major ISO 15189-oriented laboratory management areas. The remaining work is not architectural; it is mainly about deeper automation, evidence capture, and review-pack generation.

---

## 中文

### 目标

以 `Odoo 19 企业版` 作为实验室管理平台底座，以 `laboratory_management` 作为实验室专业逻辑层，共同支撑符合 `ISO 15189` 导向的医学实验室运行体系。

### 设计原则

- 企业版负责企业级电子化管理、文件、审批、协作与设备维护。
- LIMS 负责实验室专业流程、标本生命周期、分析控制、审核签发和报告逻辑。
- 不以 `PLM/ECO` 作为实验室变更控制主模块。
- 采用 LIMS 原生治理对象，再与 Odoo 相关模块联动。

### 建议直接使用的 Odoo 企业版模块

- `Documents`
- `Knowledge`
- `Sign`
- `Approvals`
- `Maintenance`
- `Employees`
- `Certifications`
- `Helpdesk`
- `Project`
- `Spreadsheet / BI`

### 功能分工

| ISO导向功能域 | Odoo企业版负责 | LIMS负责 | 当前状态 |
|---|---|---|---|
| 受控文件 / SOP | Documents, Knowledge, Sign | SOP关联、放行阻断引用 | 已有基础，需继续联动 |
| 变更控制 | Approvals, Documents, Sign | `lab.change.control` 与生效阻断、证据包 | 基础已完成 |
| 人员能力与授权 | Employees, Certifications | `lab.service.authorization`、培训与放行校验 | 基础已完成 |
| 设备维护 | Maintenance | 实验室仪器扩展、校准、运行阻断 | 基础已完成 |
| 校准溯源 | Documents存证 | 校准记录、到期提醒、过期阻断 | 基础已完成 |
| 前分析流程 | 无 | 申请、患者、医生、标本组合 | 已完成 |
| 分析中流程 | 无 | analysis、worksheet、plate、run、试剂批号、QC | 基础已完成 |
| 分析后流程 | Discuss/Chatter可辅助 | 技术审核、医学审核、报告发布、portal | 已完成 |
| 不符合 / CAPA | Helpdesk/Project可辅助 | `lab.nonconformance` 与治理联动 | 基础已完成 |
| 风险管理 | Project可辅助 | `lab.risk.register` | 基础已完成 |
| 医疗废弃物 | 无 | `lab.medical.waste.batch` | 基础已完成 |
| 委外检测 | Contacts可辅助 | 委外实验室与委外订单流程 | 基础已完成 |
| 室间质评 / EQA | Spreadsheet可汇总 | EQA、closure、compliance | 基础已完成 |
| 方法学验证 | Documents存证 | `lab.method.validation` | 基础已完成 |
| 管理评审指标 | Spreadsheet / BI | KPI snapshot、compliance snapshot | 已有基础，需增强 |

### 当前已经比较成型的部分

- 申请、样本、分析、审核、发布、portal 主流程
- 病理基础流程
- QC / EQA 基线流程
- 变更控制、治理证据、风险、废弃物、校准基础
- 委外检测基础
- 外部 API 与接口基础

### 为更强 ISO15189 就绪度仍建议继续加强的部分

1. `Documents / Sign / Approvals` 深度联动  
- 从变更控制直接发起审批  
- 从治理对象直接关联签署请求  
- 减少手工填写 reference

2. 质控统计深度  
- Westgard 规则细化  
- 趋势图、失控调查看板  
- EQA 闭环统计包自动化

3. 管理评审自动包  
- 月度/季度管理评审输出  
- 将异常、CAPA、风险、废弃物、TAT、QC、EQA、委外指标统一汇总

4. 接口验证包  
- 接口确认与变更历史  
- 消息测试案例  
- 接口证据链

5. 病理深化  
- 更丰富的 synoptic 模板库  
- addendum / amendment  
- 图像驱动的审核工作流

### 结论

可以。  
当前架构已经能覆盖大部分 ISO 15189 导向的实验室管理需求。后续重点不再是“有没有模块”，而是继续增强“自动化证据、深度联动、统计评审包”。

---

## ไทย

### เป้าหมาย

ใช้ `Odoo 19 Enterprise` เป็นแพลตฟอร์มการจัดการหลัก และใช้ `laboratory_management` เป็นชั้นตรรกะเฉพาะทางห้องปฏิบัติการ เพื่อรองรับการดำเนินงานที่สอดคล้องกับแนวทาง `ISO 15189`

### หลักการออกแบบ

- Enterprise ดูแลงานเอกสาร อนุมัติ ลายเซ็น การบำรุงรักษา และการทำงานร่วมกัน
- LIMS ดูแลตรรกะห้องปฏิบัติการ วงจรตัวอย่าง การวิเคราะห์ การทวนสอบ การออกรายงาน และข้อกำหนดเฉพาะงานแล็บ
- ไม่ใช้ `PLM/ECO` เป็นแกนหลักของการควบคุมการเปลี่ยนแปลง
- ใช้วัตถุ governance ภายใน LIMS แล้วเชื่อมกับโมดูล Odoo ที่เหมาะสม

### โมดูล Odoo Enterprise ที่แนะนำให้ใช้

- `Documents`
- `Knowledge`
- `Sign`
- `Approvals`
- `Maintenance`
- `Employees`
- `Certifications`
- `Helpdesk`
- `Project`
- `Spreadsheet / BI`

### การแบ่งหน้าที่

| พื้นที่งานตามแนว ISO | บทบาทของ Odoo Enterprise | บทบาทของ LIMS | สถานะปัจจุบัน |
|---|---|---|---|
| เอกสารควบคุม / SOP | Documents, Knowledge, Sign | การอ้างอิง SOP และ release gate | มีพื้นฐานแล้ว |
| การควบคุมการเปลี่ยนแปลง | Approvals, Documents, Sign | `lab.change.control` และ evidence bundle | มีพื้นฐานแล้ว |
| สมรรถนะและสิทธิบุคลากร | Employees, Certifications | `lab.service.authorization` และเงื่อนไขก่อนปล่อยผล | มีพื้นฐานแล้ว |
| การบำรุงรักษาเครื่องมือ | Maintenance | ส่วนขยายเครื่องมือแล็บ การสอบเทียบ และ block run | มีพื้นฐานแล้ว |
| การสอบเทียบและการติดตาม | Documents เก็บหลักฐาน | calibration record, reminder, overdue block | มีพื้นฐานแล้ว |
| ขั้นตอนก่อนการวิเคราะห์ | ไม่มีโดยตรง | คำขอ ผู้ป่วย แพทย์ ชุดตัวอย่าง | ทำได้แล้ว |
| ขั้นตอนระหว่างการวิเคราะห์ | ไม่มีโดยตรง | analysis, worksheet, plate, run, QC | มีพื้นฐานแล้ว |
| ขั้นตอนหลังการวิเคราะห์ | Discuss/Chatter ช่วยเสริม | technical review, medical review, report, portal | ทำได้แล้ว |
| CAPA / nonconformance | Helpdesk / Project เสริมได้ | `lab.nonconformance` และ governance link | มีพื้นฐานแล้ว |
| การบริหารความเสี่ยง | Project เสริมได้ | `lab.risk.register` | มีพื้นฐานแล้ว |
| ขยะติดเชื้อ / ขยะการแพทย์ | ไม่มีโดยตรง | `lab.medical.waste.batch` | มีพื้นฐานแล้ว |
| งานส่งต่อภายนอก | Contacts เสริมได้ | referral lab / referral order | มีพื้นฐานแล้ว |
| EQA / PT | Spreadsheet สรุปผลได้ | EQA, closure, compliance | มีพื้นฐานแล้ว |
| Method validation | Documents เก็บหลักฐาน | `lab.method.validation` | มีพื้นฐานแล้ว |
| KPI และ management review | Spreadsheet / BI | KPI snapshot / compliance snapshot | มีพื้นฐาน แต่ควรเสริมต่อ |

### สิ่งที่ทำได้ดีแล้ว

- วงจรคำขอถึงรายงานและ portal
- workflow พยาธิวิทยาพื้นฐาน
- QC / EQA พื้นฐาน
- change control, risk, waste, calibration, governance evidence
- referral workflow
- API และ interface พื้นฐาน

### สิ่งที่ควรเสริมต่อเพื่อความพร้อม ISO 15189 ที่เข้มขึ้น

1. เชื่อม `Documents / Sign / Approvals` ให้ลึกขึ้น  
2. เพิ่มความลึกของสถิติ QC และกฎ Westgard  
3. ทำชุดรายงาน management review อัตโนมัติ  
4. เพิ่มชุดเอกสารการทดสอบ interface และ traceability  
5. พัฒนา workflow พยาธิวิทยาเชิงลึกมากขึ้น

### สรุป

สามารถทำได้ และสถาปัตยกรรมปัจจุบันไปในทิศทางที่ถูกต้องแล้ว สิ่งที่เหลือคือการเพิ่มระบบอัตโนมัติ การเชื่อม evidence และชุดรายงานเพื่อการทบทวนคุณภาพ

