# ISO 15189-Oriented User Manual

## 1. System Positioning

### EN

This system is designed to let `Odoo 19 Enterprise` and the `laboratory_management` module work together as one digital laboratory platform. Odoo manages enterprise records, approvals, documents, training, maintenance, analytics, and collaboration. The LIMS module manages laboratory-specific operations such as test requests, specimens, analyses, worksheets, referral testing, pathology, report release, governance, and portal access.

### 中文

本系统的定位，是让 `Odoo 19 企业版` 与 `laboratory_management` 模块共同构成一套数字化医学实验室平台。Odoo 负责企业级的文件、审批、培训、维护、分析和协作；LIMS 负责实验室专业流程，例如检验申请、标本、分析、worksheet、委外、病理、报告发布、治理流程和 portal。

### ไทย

ระบบนี้ถูกออกแบบให้ `Odoo 19 Enterprise` และโมดูล `laboratory_management` ทำงานร่วมกันเป็นแพลตฟอร์มห้องปฏิบัติการดิจิทัลระบบเดียว โดย Odoo ดูแลงานระดับองค์กร ส่วน LIMS ดูแลงานเฉพาะทางห้องปฏิบัติการ

## 2. Recommended Odoo Modules

### EN

Install and use:

- Documents
- Knowledge
- Sign
- Approvals
- Maintenance
- Employees
- Certifications
- Helpdesk
- Project
- Spreadsheet / BI

Do not depend on PLM/ECO as the primary laboratory change-control shell in this design.

### 中文

建议启用：

- Documents
- Knowledge
- Sign
- Approvals
- Maintenance
- Employees
- Certifications
- Helpdesk
- Project
- Spreadsheet / BI

本设计中不建议把 PLM/ECO 作为实验室变更控制的主壳。

### ไทย

แนะนำให้เปิดใช้:

- Documents
- Knowledge
- Sign
- Approvals
- Maintenance
- Employees
- Certifications
- Helpdesk
- Project
- Spreadsheet / BI

ในแนวทางนี้ไม่แนะนำให้ใช้ PLM/ECO เป็นแกนหลักของ change control

## 3. Initial Configuration Order

### EN

Use this sequence:

1. Company, users, and languages
2. Documents / Knowledge / Sign / Approvals / Maintenance
3. Laboratory master data
4. Patients, physicians, departments, institutions
5. Services and panels
6. Report templates and interpretation profiles
7. Dynamic forms
8. Request-type catalog rules
9. Reagent lots and assay kits
10. Instruments and calibration policies
11. Quality baseline
12. Referral laboratories
13. Governance baseline
14. Portal users and portal validation

### 中文

建议按以下顺序配置：

1. 公司、用户、语言
2. Documents / Knowledge / Sign / Approvals / Maintenance
3. 实验室主数据
4. 患者、医生、科室、机构
5. Service 与 Panel
6. 报告模板与 interpretation profile
7. 动态表单
8. request type 目录范围规则
9. 试剂盒与试剂批号
10. 仪器与校准策略
11. 质量基线
12. 委外实验室
13. 治理基线
14. portal 用户与 portal 验证

### ไทย

ลำดับการตั้งค่าที่แนะนำ:

1. บริษัท ผู้ใช้ และภาษา
2. Documents / Knowledge / Sign / Approvals / Maintenance
3. master data ของห้องปฏิบัติการ
4. ผู้ป่วย แพทย์ แผนก และหน่วยงานลูกค้า
5. service และ panel
6. report template และ interpretation profile
7. dynamic form
8. กฎ catalog ของ request type
9. reagent lot และ assay kit
10. เครื่องมือและนโยบาย calibration
11. quality baseline
12. referral laboratory
13. governance baseline
14. portal user และการทดสอบ portal

## 4. Master Data Configuration

### EN

Menu path:

- `Laboratory > Configuration > Organization > Master Data`

Configure:

- department types
- sample types
- priority types
- request types
- risk types
- waste types
- waste treatment methods
- calibration types
- result units

Logic:

- all multilingual selectable values should be master data instead of hard-coded selections
- English is the source language
- Chinese and Thai translations should be maintained through standard Odoo translation flow

### 中文

菜单路径：

- `Laboratory > Configuration > Organization > Master Data`

需要配置：

- 科室类型
- 标本类型
- 优先级
- request type
- 风险类型
- 废弃物类型
- 废弃物处置方式
- 校准类型
- 结果单位

配置逻辑：

- 所有可选内容尽量做成主数据，不要硬编码
- 英文作为源语言
- 中文和泰文通过 Odoo 标准翻译机制维护

### ไทย

เส้นทางเมนู:

- `Laboratory > Configuration > Organization > Master Data`

ต้องตั้งค่า:

- ประเภทแผนก
- ประเภทสิ่งส่งตรวจ
- ระดับความเร่งด่วน
- request type
- ประเภทความเสี่ยง
- ประเภทขยะ
- วิธีการกำจัดขยะ
- ประเภทการสอบเทียบ
- หน่วยผลตรวจ

หลักการ:

- ค่าที่เลือกได้ควรเป็น master data ไม่ใช่ hard-code
- ใช้ภาษาอังกฤษเป็นต้นทาง
- จีนและไทยใช้ระบบแปลมาตรฐานของ Odoo

## 5. Catalog Configuration

### EN

Menu paths:

- `Laboratory > Configuration > Test Catalog > Analysis Services`
- `Laboratory > Configuration > Test Catalog > Analysis Panels`

Service configuration should define:

- code
- name
- department
- sample type
- result type
- reference and critical values
- unit
- turnaround time
- reagent-lot requirement
- referral permission
- auto interpretation rule if needed

Panel configuration should define:

- panel code
- panel name
- included services
- intended ordering use case

Use service for single analytes. Use panel for bundled commercial or operational offerings.

### 中文

菜单路径：

- `Laboratory > Configuration > Test Catalog > Analysis Services`
- `Laboratory > Configuration > Test Catalog > Analysis Panels`

Service 应定义：

- 编码
- 名称
- 科室
- 标本类型
- 结果类型
- 参考值与危急值
- 单位
- TAT
- 是否要求试剂批号
- 是否允许委外
- 是否启用自动判读规则

Panel 应定义：

- panel 编码
- panel 名称
- 包含哪些 service
- 适用的送检场景

单项检测用 service，打包检测用 panel。

### ไทย

เส้นทางเมนู:

- `Laboratory > Configuration > Test Catalog > Analysis Services`
- `Laboratory > Configuration > Test Catalog > Analysis Panels`

Service ควรกำหนด:

- รหัส
- ชื่อ
- แผนก
- ประเภทสิ่งส่งตรวจ
- ประเภทผลตรวจ
- ค่าอ้างอิงและค่าฉุกเฉิน
- หน่วย
- TAT
- ต้องใช้ reagent lot หรือไม่
- อนุญาต referral หรือไม่
- กฎการแปลผลอัตโนมัติถ้าจำเป็น

Panel ควรกำหนด:

- รหัส panel
- ชื่อ panel
- service ที่รวมอยู่
- รูปแบบการสั่งตรวจที่ต้องการ

## 6. Request Rules and Portal Logic

### EN

Request type controls which services or panels are visible and orderable for:

- individual requests
- institution requests

Menu path:

- `Laboratory > Configuration > Workflow & SOP > Request Types`

Rules to maintain:

- allowed services
- allowed panels
- exclude selected toggle
- portal visibility logic
- institution-specific catalog rules if required

Portal should not expose everything to every user. The request type and institution catalog scope must control visibility.

### 中文

Request type 用来控制不同送检类型可见和可申请的项目：

- 个人送检
- 机构送检

菜单路径：

- `Laboratory > Configuration > Workflow & SOP > Request Types`

主要规则：

- 允许哪些 service
- 允许哪些 panel
- 是否排除所选项
- portal 可见性
- 机构级目录范围约束

Portal 不应对所有用户开放全部项目，必须由 request type 和机构规则控制。

### ไทย

Request type ใช้ควบคุมว่า service หรือ panel ใดสามารถมองเห็นและสั่งตรวจได้สำหรับ:

- คำขอส่วนบุคคล
- คำขอจากหน่วยงาน

เส้นทางเมนู:

- `Laboratory > Configuration > Workflow & SOP > Request Types`

กฎหลัก:

- service ที่อนุญาต
- panel ที่อนุญาต
- ตัวเลือก exclude selected
- การมองเห็นใน portal
- กฎ catalog เฉพาะแต่ละหน่วยงาน

## 7. Sample and Result Workflow

### EN

Standard sequence:

1. create request
2. submit
3. triage
4. prepare quote if needed
5. approve quote
6. create samples
7. receive sample
8. start testing
9. complete analyses
10. verify result
11. technical review
12. medical review
13. release report

Key rule:

- technical reviewer and medical reviewer should be different users when reviewer separation is enabled

### 中文

标准流程：

1. 建立申请
2. 提交
3. 分诊/受理
4. 报价
5. 报价批准
6. 建立样本
7. 接收样本
8. 开始检测
9. 完成分析
10. 结果核验
11. 技术审核
12. 医学审核
13. 发布报告

关键规则：

- 若启用审核人分离，技术审核人与医学审核人必须不同

### ไทย

ลำดับมาตรฐาน:

1. สร้างคำขอ
2. ส่งคำขอ
3. triage
4. เตรียมใบเสนอราคา
5. อนุมัติใบเสนอราคา
6. สร้างตัวอย่าง
7. รับตัวอย่าง
8. เริ่มตรวจ
9. บันทึกผลการวิเคราะห์
10. verify result
11. technical review
12. medical review
13. release report

กฎสำคัญ:

- หากเปิด reviewer separation ผู้ทวนสอบทางเทคนิคและผู้ทบทวนทางการแพทย์ต้องเป็นคนละคน

## 8. Instruments, Maintenance, and Calibration

### EN

Use Odoo `Maintenance` as the equipment master. Use `Laboratory > Instruments` as the laboratory extension layer.

Recommended setup:

1. create equipment in Maintenance
2. create or link Lab Instrument
3. define department and mapping
4. define calibration policy
5. define interval, warning days, grace days
6. enable block on overdue calibration
7. record each calibration event

If a maintenance request affects measurement performance, mark `Requires Recalibration`. Completion of that maintenance request should create a calibration task/record.

### 中文

建议将 Odoo `Maintenance` 作为设备主档，`Laboratory > Instruments` 作为实验室扩展层。

配置步骤：

1. 在 Maintenance 建立设备
2. 建立或关联 Lab Instrument
3. 配置科室和项目映射
4. 配置校准策略
5. 配置周期、预警天数、宽限天数
6. 启用校准过期阻断
7. 录入每一次校准记录

如果维修影响测量性能，应勾选 `Requires Recalibration`，维修完成后应自动产生再校准任务/记录。

### ไทย

แนะนำให้ใช้ `Maintenance` เป็น equipment master และใช้ `Laboratory > Instruments` เป็นชั้นขยายเฉพาะงานแล็บ

ขั้นตอน:

1. สร้างอุปกรณ์ใน Maintenance
2. สร้างหรือเชื่อม Lab Instrument
3. ตั้งค่าแผนกและ test mapping
4. กำหนดนโยบาย calibration
5. กำหนดรอบการสอบเทียบ วันเตือน และ grace days
6. เปิด block เมื่อ calibration หมดอายุ
7. บันทึก calibration ทุกครั้ง

## 9. Quality and Method Validation

### EN

Menu areas:

- QC Materials
- QC Runs
- QC Trend Profiles
- Quality Programs
- Internal Audits
- Training Sessions
- KPI Snapshots
- EQA Schemes
- EQA Rounds
- Compliance Reports
- Method Validation

Method validation should be approved before release for services marked as requiring validation.

### 中文

主要菜单：

- QC Materials
- QC Runs
- QC Trend Profiles
- Quality Programs
- Internal Audits
- Training Sessions
- KPI Snapshots
- EQA Schemes
- EQA Rounds
- Compliance Reports
- Method Validation

对于要求方法学验证的项目，方法学验证必须批准通过后方可放行。

### ไทย

เมนูหลัก:

- QC Materials
- QC Runs
- QC Trend Profiles
- Quality Programs
- Internal Audits
- Training Sessions
- KPI Snapshots
- EQA Schemes
- EQA Rounds
- Compliance Reports
- Method Validation

สำหรับ service ที่กำหนดให้ต้องมี method validation จะต้องอนุมัติ validation ก่อนปล่อยผล

## 10. Governance, Risk, Waste, and Change Control

### EN

Core governance menus:

- Change Control
- Governance Evidence
- Risk Register
- Medical Waste
- CAPA / Nonconformance

Recommended logic:

- every controlled change should have impact assessment
- every effective change should have approval/document/signature/training evidence
- risks should be linked to services, instruments, methods, or changes where applicable
- waste should be traceable from generation through disposal

### 中文

核心治理菜单：

- Change Control
- Governance Evidence
- Risk Register
- Medical Waste
- CAPA / Nonconformance

建议逻辑：

- 每个受控变更都要有影响评估
- 每个生效变更都应有审批/文件/签名/培训证据
- 风险应尽量关联到项目、仪器、方法或变更
- 废弃物应从产生到处置全程可追溯

### ไทย

เมนู governance หลัก:

- Change Control
- Governance Evidence
- Risk Register
- Medical Waste
- CAPA / Nonconformance

หลักการ:

- ทุกการเปลี่ยนแปลงที่ควบคุมต้องมี impact assessment
- ทุกการเปลี่ยนแปลงที่มีผลใช้ต้องมี evidence ด้าน approval / document / signature / training
- ความเสี่ยงควรเชื่อมกับ service เครื่องมือ วิธีการ หรือการเปลี่ยนแปลงที่เกี่ยวข้อง
- ขยะต้องติดตามได้ตั้งแต่เกิดจนถึงกำจัดเสร็จ

## 11. Referral Testing

### EN

Referral workflow:

1. configure referral laboratory
2. define supported services/panels
3. enable referral on relevant services
4. create referral order from sample
5. send to external laboratory
6. receive external result
7. complete conformity review
8. apply result to analysis
9. continue internal review and release

Conformity review must be completed before referral order completion.

### 中文

委外流程：

1. 配置委外实验室
2. 配置支持的 service/panel
3. 在相应 service 上启用委外
4. 从 sample 建立 referral order
5. 发往外部实验室
6. 接收外部结果
7. 完成符合性审核
8. 将结果写回 analysis
9. 继续内部审核和报告发布

符合性审核未完成前，不允许完成委外单。

### ไทย

workflow การส่งตรวจภายนอก:

1. ตั้งค่า referral laboratory
2. กำหนด service/panel ที่รองรับ
3. เปิด referral บน service ที่เกี่ยวข้อง
4. สร้าง referral order จาก sample
5. ส่งไปยังห้องปฏิบัติการภายนอก
6. รับผลจากภายนอก
7. ทำ conformity review
8. นำผลกลับเข้า analysis
9. ดำเนินการทบทวนภายในและปล่อยรายงานต่อ

## 12. Portal Operation

### EN

Portal functions available:

- dashboard
- request submission
- request import
- report tracking
- H5 report viewing
- PDF report download
- ZIP report bundle download

Recommended validation:

- test both individual portal and institution portal
- verify language preference
- verify report visibility scope
- verify request-type-based catalog visibility

### 中文

Portal 主要功能：

- dashboard
- 申请提交
- 批量导入申请
- 报告跟踪
- H5 报告查看
- PDF 报告下载
- ZIP 批量下载

建议验证：

- 同时测试个人 portal 和机构 portal
- 验证语言偏好
- 验证报告可见范围
- 验证 request type 对目录可见性的影响

### ไทย

ความสามารถหลักของ portal:

- dashboard
- ส่งคำขอ
- นำเข้าคำขอแบบ batch
- ติดตามรายงาน
- ดูรายงานแบบ H5
- ดาวน์โหลด PDF
- ดาวน์โหลด ZIP หลายรายงาน

## 13. Suggested Role SOP

### EN

- Reception: request review, patient/specimen completeness, accession
- Analyst: receive sample, test execution, reagent lot and result completion
- Technical reviewer: technical approval, result plausibility, lot/QC compliance
- Medical reviewer: medical approval, report appropriateness
- Quality manager: QC, EQA, CAPA, risk, change control, waste oversight
- Equipment manager: maintenance and calibration follow-up
- Referral coordinator: external laboratory communication and conformity review
- Portal coordinator: institution onboarding and portal scope validation

### 中文

- 受理人员：审核申请、患者/标本完整性、接收建档
- 检验人员：接样、检测执行、批号与结果录入
- 技术审核人：技术审核、合理性审核、批号/QC 合规性
- 医学审核人：医学审核、报告适宜性审核
- 质量负责人：QC、EQA、CAPA、风险、变更、废弃物监管
- 设备负责人：维护与校准跟踪
- 委外协调员：对外实验室沟通与符合性审核
- portal 管理员：机构开通与权限范围检查

### ไทย

- Reception: ตรวจคำขอ ความครบถ้วนของผู้ป่วยและตัวอย่าง และ accession
- Analyst: รับตัวอย่าง ดำเนินการตรวจ บันทึก reagent lot และผล
- Technical reviewer: ทวนสอบทางเทคนิค ความสมเหตุสมผล และความสอดคล้องกับ QC/lot
- Medical reviewer: ทบทวนทางการแพทย์และความเหมาะสมของรายงาน
- Quality manager: QC, EQA, CAPA, risk, change control, waste
- Equipment manager: ติดตาม maintenance และ calibration
- Referral coordinator: ประสานงานห้องปฏิบัติการภายนอกและ conformity review
- Portal coordinator: onboarding หน่วยงานและตรวจสอบ scope ของ portal

## 14. Practical Closing Advice

### EN

For ISO-oriented use, do not stop at basic record creation. The system should be operated with:

- role separation
- electronic evidence
- controlled master data
- release gates
- training and authorization review
- recurring KPI review

### 中文

如果按 ISO 导向运行，不能只做到“有记录”。还需要真正落实：

- 角色分离
- 电子证据
- 主数据受控
- 发布阻断
- 培训与授权复审
- 周期性 KPI 评审

### ไทย

หากจะใช้งานตามแนว ISO จริง ไม่ควรหยุดแค่การบันทึกข้อมูล แต่ต้องใช้งานร่วมกับ:

- การแยกบทบาท
- electronic evidence
- master data ที่ควบคุมได้
- release gate
- การทบทวน training และ authorization
- การติดตาม KPI อย่างสม่ำเสมอ

