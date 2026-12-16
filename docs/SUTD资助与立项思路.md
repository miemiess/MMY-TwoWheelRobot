# SUTD 资助与立项思路

[项目首页](../README.md) · [V2.1 方案企划](方案企划.md) · [选型与负载预算](../hardware/bom/选型与负载预算表_待定.md)

更新于 2026-12-17。以下是申请准备材料。项目尚处于方案阶段，预算中不预先扣除任何资助。资格、金额、截止日期和报销范围以各项目当期公告为准。

## 1. 验证校园背包搬运需求

设想的使用者在校园内步行，机器人跟随搬运书包或器材。先限定一条有人看护的测试路线，记录转弯、坡道、砖缝和减速带对跟随距离及载物平台姿态的影响。电梯、门禁与跨楼宇自主配送暂不纳入首轮测试。

- **需求访谈**　计划访谈 15–20 位同学，了解常用路线、负载、需要协助的路段，以及希望如何随时停止跟随。访谈人数是本项目建议。
- **技术问题**　同一负载和路线下，比较固定腿高与主动调平时载物平台的倾角、垂向加速度和耗电。用记录说明轮足结构带来的变化。
- **形态演进**　先用单体双轮足做轻载跟随，随后验证两台单体拼接后的承载与协同。3–5 kg 是合体阶段的设计目标，需先完成空重和关节扭矩校核。

## 2. 研究、创业与加工资源

| 渠道 | 校方公布的支持或资源 | 本项目可以准备什么 |
|---|---|---|
| [IROP / IROP+](https://www.sutd.edu.sg/campus-life/students-opportunities-programme/innovation-and-research-opportunities-programme/programme/local-irop/) | 获批的 IROP 方案有 S$1,500 材料和耗材经费。IROP+ 面向符合条件的 Term 6 本科生，材料和耗材经费为 S$3,000。 | 联系机器人、控制或机电方向导师，提出单体与合体动力学、不同腿高下的平衡控制对比实验。 |
| [UROP 学生指南](https://www.sutd.edu.sg/guide-for-students-urop/) | 指南列出获批项目 S$1,500 的材料和耗材支持。 | 先核对所在学期的项目名称和适用渠道，避免将 UROP 与 IROP 当作两笔可叠加的预算。 |
| [Baby Shark Fund · 2K](https://www.sutd.edu.sg/enterprise/venture-innovation-entrepreneurship/support/funding/available-grants/) | S$2,000，侧重需求验证和早期原型。 | 提交访谈结论、使用场景和第一台双轮足的轻载跟随演示。 |
| [Baby Shark Fund · 6K](https://www.sutd.edu.sg/enterprise/venture-innovation-entrepreneurship/support/funding/available-grants/) | S$6,000，侧重已有初步进展的团队和可衡量的试点。 | 准备试用反馈或合作意向，列出第二台单体、拼接件和试点测试的费用。 |
| [Entrepreneurship Capstone](https://www.sutd.edu.sg/enterprise/venture-innovation-entrepreneurship/entrepreneurship-capstone) | 创业方向的 Capstone 项目可申请 S$4,000 支持。 | 在毕业设计阶段评估模块化搬运平台的需求、维护成本与试点范围。 |
| [Fabrication Lab](https://www.sutd.edu.sg/innovation/fabrication-lab) | 校内加工资源。 | 确认设备权限、培训、机时和材料费用，先试制电机支架和双机拼接件。 |
| [Fifth Row](https://www.sutd.edu.sg/campus-life/student-life/student-organisations-fifth-row/) | 学生组织与团队交流渠道。 | 寻找机械、控制或视觉方向的队友，了解可借用的仪器和开发板。 |

[Baby Shark Fund 项目页及 FAQ](https://www.sutd.edu.sg/enterprise/venture-innovation-entrepreneurship/baby-shark-fund)说明资助按里程碑发放，同一时间只能持有一项资助。申请前向项目方核实已有经费的兼容性。2K 和 6K 为不同申请方向，不能预先累计为 S$8,000。

## 3. 建议准备的演示和记录

1. **Phase 0**　提交一页研究问题和测试计划，附 V1.2 主板、IMU 设计检查结果和 V2.1 负载预算。将设计检查与实测数据分别列出。
2. **Phase 1–2**　录制约 60 秒的原型视频，展示单体站立、腿高调节、PC 端 RViz2 同步和轻载跟随。附测试路线、实际载荷、通信日志和人工接管记录。
3. **Phase 3**　说明第二台单体的用途，提交双机连接方案、分项预算及对照实验计划。比较相同路线下的跟随误差、平台稳定性和停止响应。
