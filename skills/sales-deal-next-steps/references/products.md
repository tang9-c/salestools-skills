# 产品参考

路线图按「产品 × 商机类型 × 当前决策环节」生成。厂商资料和公开案例用于确认产品能覆盖的工作流程。下文的岗位、阻碍和比较对象是据此整理的访谈线索。用本商机的纪要、招标要求或客户确认核实后，再写入路线图；对外邮件只使用本次双方谈到的内容。

## Zoho 商机类型与沟通记录

只用本轮商机详情。搜索候选只用于定位。仅当 `deal.crmCode` 和 `deal.dealType` 非空且 `deal.dealTypeMatched` 为布尔值 true 时，才按下表完整匹配 Type，忽略首尾空格与英文大小写。此标记由服务端按个人授权所属组织核对。表中列出的是各组织选项的合集，不能跨组织套用。不要展示组织代码或匹配标记。

标记缺失或为假时，连括号注释、疑似场景也不能从原值推断。按本单可核实的沟通内容独立判断。若没有能区分场景的材料，只问「客户最近具体提出了什么需求？」然后停止。不要用连接 ID、标题、前缀或其他商机补全类型。

| Type | 优先核对的场景 | 沟通中先核对什么 |
| --- | --- | --- |
| PLM | 系统项目 | 变更流程、涉及部门、系统接口与推广范围 |
| CAD | CAD 交易待核实 | 先问使用现状与这次变化，再区分正版化、新购、增购、升级、续费或替换 |
| QMS | 系统项目 | 质量问题、责任部门与验收范围 |
| IDaaS | 产品线索 | 应用范围和接入要求 |
| OKR | 产品线索 | 使用部门和推广目标 |
| MDM | 产品线索 | 具体产品、管理对象与责任人 |
| BI | 产品线索 | 报表需求、数据来源和业务负责人 |
| SPD | 产品线索 | 产品含义、使用部门和交付范围 |
| DCC | 产品线索 | 产品含义、现有流程和交付范围 |
| 订阅续费 | 续费 | 核实产品、到期权益和续订范围 |
| 其它 | 待核实 | 请客户说明现状及希望改变的事 |
| SW LC | 正版化 | 先看 CAD 使用情况、客情和组织架构，再核实采购有无启动 |
| SW | CAD 交易待核实 | 核实 SolidWorks 使用场景和本次变化，不预设新购或正版化 |
| SW SS | 续费 | 核实 SolidWorks 到期权益、保留席位及降配风险 |
| PDM | 产品线索 | 核实图文档管理范围，区分单项许可与跨部门实施 |
| PDM SS | 续费 | 核实 PDM 维护范围、服务到期及不续的实际影响 |
| SIM | 产品线索 | 核实产品、验证任务和验收人，不猜具体品牌 |

- 类型只决定先查什么。逐项比对近期邮件、通话、会议、跟进记录中的说话人、日期、涉及产品和实际动作。引用本次证据。CRM 字段和销售判断不能证明买方承诺。无沟通时保留初步方向，标出待核实，不判已立项、已续费或已成交。
- 同一范围以最新可核实的买方行动为准，简述与 CRM 的差异。销售转述、旧 AI 摘要或客户礼貌回复不能推翻事实。若矛盾未解，保留两种说法并优先澄清。不同产品、续费与新增、存量服务与新实施分别判断。客户明确拒绝或暂缓时不继续催单。
- 未启动采购的正版化用三项开发复盘。续费先查到期日、实际使用、保留或缩减范围、流失原因、批准人和最迟下单日。核实不续具体失去哪些权益，不预设停用。下一步找能确认最大缺口的人，如向管理员核对到期清单。明确是续约时不套新系统立项或试点流程。
- 只有产品线索时按沟通选择交易类型，跨部门落地、替换、独立试点用完整项目框架。未知组织、旧版结果缺字段、无权限、空值、`-None-`、未列类型及历史停用值「续订」均仅按可见材料判断。无依据时只问一个能区分场景的问题。不自动修正 CRM。

## 商机类型

复盘和下一步共用本页。对每个采购范围先确认产品、交易类型和买方正在做的决定，附证据。CAD 产品统一写 Creo、CATIA、SolidWorks（含 SOLIDWORKS 写法）。Windchill、费根堡 QMS、Abaqus、CST 沿用各自产品指引。客户现用的软件、比较对象与拟购产品分别记录。

| 类型 | 识别依据与下一步要核实的结果 |
| --- | --- |
| 新购 | 首次采购该产品。核实设计任务、交付格式、版本模块、席位需求及验收人。 |
| 增购 | 原有部署增加席位或模块，扩容、加购归到增购。用新增用户和现有可用授权核实净缺口及到岗日。 |
| 续费 | 现有使用权或服务到期。核对到期日、使用率、保留或降配数量、审批人和最迟下单日。 |
| 升级 | 更换版本或提升配置。核实旧版限制、升级权益、兼容性、迁移成本和切换窗口。 |
| 正版化 | 销售主动开发是常见起点。经理明确指定正版化或记录显示我方在开展正版化开发时，先核对销售掌握的 CAD 使用情况、客情关系和客户组织架构。客户明确启动采购后再核实授权主体、权益、数量、预算及期限。 |
| 替换 | 用新平台替代现用工具。核实历史模型可编辑性、迁移验收、培训、切换及回退，比较维持现状的成本。 |
| 系统项目 | 集团标准化、跨部门推行或多系统集成。核实立项、业务收益、决策链、接口和推广责任。 |
| 试点 | 只承诺了验证时，核实样件、环境、验收人及通过后的决定。已有明确采购类型时把试点记作验证环节。 |

**正版化分流优先于类型待核实和通用决策环节。** 已知开发方向即可复盘，具体品牌、授权情况和采购意向可未知。只有 CAD 产品名时不推定正版化。区分我方主动接触、客户同意盘点、买方正式启动采购。客户愿意交流、提供名单、索取参考价都可能仍处在摸底期。以客户确认的请购、授权采购人正式询价或明确委托制定采购方案等行动作为转入采购的依据，附上来源。只对已确认的范围转段。客户暂缓或拒绝时尊重其决定。

集团推广、平台替换和复杂集成优先按完整项目复盘，即使报价单只写新增许可。单纯续期同时新增席位时分开核对存量与增量。升级附送权益与额外购买分别计算。范围拆不开时按完整项目核验，保留各项缺口。仅有产品名、销售猜测或证据冲突时写「类型待核实」，先问「现有授权能覆盖哪些人，这次要解决什么变化？」。

## 决策环节

需求确认 → 技术验证 → 方案与报价 → 商务与采购 → 签约。当前环节按买方最近的实际行动判断，不按 CRM 阶段字段。

| 环节 | 通用目标承诺 |
| --- | --- |
| 需求确认 | 买方说清问题和目标，并引荐下一位参与者。 |
| 技术验证 | 买方提供样件、数据或环境，并确认通过标准和认可人。 |
| 方案与报价 | 买方确认范围、数量和评审节点。 |
| 商务与采购 | 买方说明采购、法务和付款流程的负责人和周期。 |
| 签约 | 买方确认签约日期和签字人。 |

## 按产品

### Creo

- **场景与角色**　系列产品改型、大装配和关联出图。先找机械设计负责人或产品平台负责人确认变型规则，请 CAD 管理员和主设选样，图纸接收方核对变更是否传到下游。涉及 Creo 与 Windchill 工作区时，再请 PDM 管理员。 [Girbau 案例](https://www.ptc.com/en/case-studies/girbau-engineering-transformation-creo-windchill)
- **阻碍与比较对象**　先分清旧模型只需参照、要继续编辑，还是必须保留可维护的参数关系。问骨架/族表、工程图关联、历史定制和供应商文件版本是否影响迁移。维持 Pro/ENGINEER 或现有 Creo 版本是升级基线；客户允许换型时，可拿 NX 或 SOLIDWORKS 跑同一变型任务。多 CAD 引用、原生编辑和历史特征迁移分别验收。 [Renold 迁移案例](https://www.ptc.com/en/case-studies/renold-transforms-global-collaboration-with-ptc-solutions) · [Creo Unite 文档](https://support.ptc.com/help/creo/creo_pma/r13/usascii/data_exchange/creo_unite/About_PTC_Creo_Unite.html) · [NX CAD](https://www.siemens.com/en-us/technology/nx-cad/)
- **验证与邮件请求**　请设计负责人选一次实际改型，提供装配、关键零件和关联图纸，约定检查模型重建、图纸更新和交接结果。报价前确认需要替换、保留或新增的岗位与模块。

### CATIA

- **场景与角色**　主机厂协同交付、车身与复杂曲面或模具设计。先找项目交付负责人拿客户数据规范，再请曲面或结构设计师选样、主机厂数据接口人确认验收；涉及 CATIA V5 与 3DEXPERIENCE 并存时请 CAD/PLM 管理员。 [Şahince Otomotiv 案例](https://www.3ds.com/insights/customer-stories/sahince-otomotiv-metal-deep-drawing) · [CATIA 数据交换文档](https://3dswym.3dexperience.3ds.com/wiki/catia-user-community/data-exchange-between-catia-v5-and-3dexperience_FB7NO1rhSjqWYcbBueD14A)
- **阻碍与比较对象**　先问接收方是否指定版本、原生文件、装配引用与可编辑性，再问曲面连续性、客户模板及检验规则。沿用 V5、切换 3DEXPERIENCE CATIA、采用 NX 都可能是不同项目的比较基线。接收方允许中性格式时，可评估 STEP 交付并检查返改及丢失的信息。 [达索迁移说明](https://www.3ds.com/support/documentation/resource-library/migrating-dec/catia-v5-3dexperience-powerby-r2026x-using-edat) · [西门子 CAD 互操作](https://www.siemens.com/en-us/products/designcenter/cad-software/cad-interoperability/)
- **验证与邮件请求**　请交付负责人提供脱敏交付规范和一个曾被退回或需要返改的样件，并确认由谁检查交换后的曲面、装配及属性。报价前按项目确认需要的角色和工作环境。

### SolidWorks

- **场景与角色**　非标设备、包装线、大装配和钣金出图。先找机械设计主管和装配主设，拉工艺或车间接图人员核对图纸、BOM 及展开件，旧库由 PDM 管理员核对引用与版本。 [Schur Automation 案例](https://www.solidworks.com/customer-story/schur-automation-engineers-smarter-packaging-lines/)
- **阻碍与比较对象**　查大装配性能、标准件库和配置、工程图及 BOM 联动、钣金展开件交付、共享盘或旧 PDM 的文件引用。用现有 DWG/Excel 流程做基线；对方若评估 Autodesk Inventor，用同一套装配改型检查图纸、BOM 和外部模型引用。软件包、PDM 和实施范围分别核对。 [Inventor AnyCAD 文档](https://help.autodesk.com/cloudhelp/2025/ENU/Inventor-Help/files/GUID-7FACB50F-ED00-419D-8C23-F98283CCD8F8.htm)
- **验证与邮件请求**　请主管选一套近期改过的设备装配，明确干涉检查、工程图与 BOM 的验收人；涉及钣金时加一份实际车间接收的展开件。

### Windchill

- **场景与角色**　从 CAD 与图文档受控延伸到工程变更、eBOM/mBOM 及发放。找管理层发起人确认范围，由研发变更负责人和工艺/BOM 负责人讲清交接，生产核对生效版本，IT 与 ERP/MES 负责人确认接口。 [Girbau 案例](https://www.ptc.com/en/case-studies/girbau-engineering-transformation-creo-windchill) · [Polaris 案例](https://www.ptc.com/en/case-studies/polaris-drives-digital-transformation)
- **阻碍与比较对象**　查物料编码归属、历史版本与审批迁移、变更生效与回传失败处置。只管图文档时比较现有 PDM；做跨部门 BOM 与变更时可比较 Teamcenter，或沿用 PDM 加 ERP 审批。先核对哪套系统拥有 BOM 和发布状态，避免只对比功能清单。 [PTC Windchill 产品说明](https://www.ptc.com/en/products/windchill) · [PTC 公布的 LS Industrial Systems 选型案例](https://www.ptc.com/en/case-studies/ls-industrial-systems)
- **验证与邮件请求**　请研发、工艺、生产及接口负责人用一张脱敏变更单，走查从设计版本、工艺 BOM 到生产收件的全过程。报价前确认首期工厂、迁移对象、接口及验收责任。

### 费根堡 QMS

先找质量总监或工厂质量经理，确认首期要解决哪条质量流程，及由谁对指标负责。业务负责人带实际单据，信息化负责人确认接口。在协创数据公开案例中，来料流程涉及收货任务、PLM 图纸与检验规范，制程流程涉及扫码、审批与生产 BOM。这些交接点可直接用来设计访谈。 [费根堡协创数据案例](https://www.feigenbaum.ai/resource/successfulcase/digital-transformation-of-sharetronic-quality/)

| 业务切入点 | 优先找谁 | 阻碍与验证材料 |
| --- | --- | --- |
| 供应商质量与来料检验（IQC） | 供应商质量工程师（SQE）、IQC 主管、仓储收货和 ERP 负责人。供应商考评或整改涉及采购时再拉采购。 | 用同一物料的一批收货记录走查物料编码、供应商批次、抽样规则、图纸版本、验收判定与 ERP 过账。现场确认来料不合格品如何隔离、如何通知供应商、谁有权放行。 |
| 制程质量与统计过程控制（SPC） | 制程质量工程师（PQE）、巡检员或班组长、工艺及 MES/量测设备负责人。 | 选一条线和一个关键尺寸，用历史测量序列检查采集频率、规格与控制限、告警派单、处置和复验。先确认量具与工位数据能否对应工单、产品和批次。 |
| 客诉与不合格闭环（8D、CAPA） | 客户质量（CQE）或售后质量负责客诉，生产或 SQE 承接整改，质量负责人验证效果。批次追溯需要 MES/ERP 人员参与。 | 用一单脱敏客诉，从出货批次定位工单和相关来料，再跟踪临时遏制、根因、责任人、期限和有效性验证。核实跨部门任务是否有真实签收，以及原客户模板是否需要保留。 |
| 新品质量策划或体系审核 | 汽车零部件场景找 APQP 项目质量、产品/工艺工程师及负责 PPAP 提交的人；审核场景找体系负责人及整改部门。 | 新品场景选一个料号核对 FMEA、控制计划和 PPAP 证据版本，确认图纸变更后由谁更新。审核场景用一次内审不符合项检查整改证据和关闭权限。 |

模块依据见 [费根堡供应商质量](https://www.feigenbaum.ai/products-list/supplier-quality/)、[制程质量](https://www.feigenbaum.ai/products-list/process-quality/)、[问题管理](https://www.feigenbaum.ai/products-list/car-management/)与[汽车零部件方案](https://www.feigenbaum.ai/solution/solutions-auto-parts-industry/)。

- **比较对象**　单点来料检验，先和现有 ERP 质检比较，例如 SAP S/4HANA QM 的检验批和使用决策。单点制程采集，先走查现有 MES 质检、设备采集与 SPC 报表。跨供应商和客诉整改，再比较 Siemens Opcenter Quality 的供应商投诉流程，或客户现有的 Excel、邮件、OA 审批。按本次范围对比谁负责采集、放行、追溯和整改签核，确认是补充现有系统还是替换相关模块。 [SAP 质量管理功能](https://learning.sap.com/courses/applying-sap-s-4hana-quality-management/identifying-the-sap-s-4hana-quality-management-functions_cfc42f85-b1d7-4858-bd8f-eecec7d90d27) · [Siemens 供应商投诉管理](https://resources.sw.siemens.com/en-US/fact-sheet-automate-supplier-based-complaint-processes/)
- **验证与邮件请求**　按买方当前优先流程选一张单或一批数据。来料可写“能否选最近一批需要复判的物料，请 IQC、仓储和 ERP 负责人一起走查，从收货到判定和过账？”客诉可改为请 CQE 提供一单有重复发生记录的客诉，并邀请整改责任人与验证人。报价前确认上线工厂与模块、主数据归属、接口和首期验收指标。

### Abaqus

- **场景与角色**　材料非线性、接触、大变形或瞬态动力学。找结构仿真负责人和建模工程师定义工况，试验/材料实验室提供曲线与边界，设计负责人确认结果如何用于设计决定。遇到批量求解再请 HPC 或 CAE 许可管理员。 [HCL Abaqus 案例](https://3dswym.3dexperience.3ds.com/post/simulia-community/customer-story-hcl-technologies_4t3FOSJnQ5y8CCY6EkIM7w)
- **阻碍与比较对象**　核实材料曲线、接触与加载边界、网格敏感性、收敛和计算耗时；已有脚本或材料子程序时，把复用工时计入评估。常规静力可先比现有 Ansys Mechanical，冲击或碰撞等显式场景可比 LS-DYNA。约定同样输入、结果判定与算力口径，实测偏差和求解耗时分别比较。 [Ansys Mechanical](https://ansys.synopsys.com/products/structures/ansys-mechanical) · [Ansys LS-DYNA](https://ansys.synopsys.com/products/structures/ansys-ls-dyna)
- **验证与邮件请求**　请仿真和试验双方选一套已有试验的典型工况，确认材料输入、载荷边界、对比曲线或失效判据及允许偏差；再按模型规模、并发与求解方式确认配置。

### CST

- **场景与角色**　天线与射频器件、整机 EMC、高速互连。天线案例先找天线/RF 工程师与测试负责人；整机 EMC 拉硬件、结构与实验室；高速互连找信号完整性工程师与板级测试人员。 [The Antenna Company 案例](https://www.3ds.com/insights/customer-stories/antenna-company-antenna-design) · [Convergentia 案例](https://www.3ds.com/insights/customer-stories/convergentia)
- **阻碍与比较对象**　先查介电参数、PCB 接地、匹配网络、端口和测量夹具，模型与实物设置有差异时先对齐。射频全波场景可用现有 Ansys HFSS 做同口径比较；如当前依赖打样实测，也记录打样周期与测试基线。比较同频段、同端口参考面下的 S 参数或方向图，再记录运行时间及内存。EMC 场景以客户确认的测试条件和发射指标为准。 [CST 测量与仿真技术资料](https://blog.3ds.com/brands/simulia/cst-lab-improving-design-measurement-simulation/) · [Ansys HFSS](https://ansys.synopsys.com/products/electronics/ansys-hfss)
- **验证与邮件请求**　请射频和测试负责人选一个样件，附频段、指标、同一设置下的测量数据与夹具说明，明确谁核对偏差。报价前确认求解场景、模型规模和并发需求。
