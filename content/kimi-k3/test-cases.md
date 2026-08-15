---
title: "Kimi K3 实测测试套件"
slug: kimi-k3
created: 2026-07-17
purpose: 一手实测素材采集。跑完后作为 research.md 和正文的「我体验到的」信源。
status: pending_run
---

# Kimi K3 实测测试套件

## 使用说明

- **3 必跑**（Case 1/2/3）+ **2 进阶**（Case 4/5）。最低跑完 1/2/3 即可撑起一篇有血肉的测评。
- **对照组**：至少 Case 1（agentic）和 Case 3（抗忽悠）在另一个模型（Claude/GPT/DeepSeek/Gemini 任一）上跑同题，形成横评锚点——没有对比就没有选型。
- **怎么记**：每个 case 末尾「结果回填」区填 3 行——K3 输出（贴片段/截图）、判定（💥惊艳/😐平庸/🚨翻车）、对照组对比。截图存 `assets/`。
- 跑完把本文件交回 Agent，作为 research 的一手素材。

---

## Case 1【必跑 · Agentic 多步规划】

**测什么**：复杂任务拆解、多约束平衡、结构化产出——Agent 底座核心。

**Prompt（直接复制）**：
> 我下周六要办一场 30 人的线下技术分享沙龙，地点上海，主题「AI Agent 落地实战」，总预算 8000 元。请给我一份能直接照着执行的筹备方案，包含：① 分模块 checklist（场地/餐饮/宣传/物料/现场流程/应急，每模块列具体待办）；② 预算分配表（每项金额，合计≤8000）；③ 关键时间节点（从今天倒推）。

**看什么**：
- 模块全不全（**有没有漏"应急/签到/复盘"**）
- 预算数字**加得对不对**、人均合理（30 人 8000 = 人均 267，场地通常占大头）
- 时间节点**真倒推**还是糊弄
- 结构化：表格 vs 一坨文字
- 💥惊艳线：表格+预算自动求和正确+有应急预案 | 🚨翻车线：预算超/加错、漏关键模块

### 结果回填
- K3 输出：![[Pasted image 20260717182752.png]]
- 判定：✅ 强（绝对值够用），但对照组 GPT-5.6 Sol 颗粒度更胜（相对值非顶尖）—— 修正此前「接近惊艳」
- 关键数据（⚠️ 视觉提取，待你核对）：
  - 预算 8 项合计 **8000 元**（场地2000 / 茶歇1200 / 嘉宾答谢1200 / 物料800 / 宣传600 / 摄影800 / 水简餐200 / 备用金1200）—— 加法正确、未超额
  - 六模块全覆盖（场地/餐饮/宣传/物料/现场流程/应急），应急含「嘉宾缺席顶场议题」
  - 时间从 D-8(7/17) 倒推到活动日(7/25)，含「放票38张按75%到场率保30人」—— 这种细节说明它真懂线下活动
  - 风格：全中文、无 AI 套话
- 小瑕疵：签到仅并入物料未单列、未单独提「复盘」
- 对照组（__模型__）：GPT-5.6 Sol，结果如下
```
下面按 **2026 年 7 月 25 日（下周六）**、上海市区、下午半天场、实际到场 30 人设计。

上海商务中心和共享办公场地通常支持按小时或半天租赁，并提供投影、白板、网络等基础设施；一线城市中型会议室常见参考价约为 400–800 元/小时，因此本方案将场地控制在 **2600 元以内**。酒店半天会议套餐可能达到 358 元/人并另收附加费用，30 人会明显超过总预算，不建议采用酒店会务套餐。

## 一、活动执行框架

**建议时间：** 13:30–17:30  
**场地使用时间：** 12:30–18:00  
**场地容量：** 至少 35 人，最好可容纳 40 人  
**人员配置：** 最低 4 名工作人员

|角色|主要职责|
|---|---|
|总负责人|预算、供应商、最终决策、应急处理|
|内容负责人|嘉宾、议程、PPT、主持和提问|
|场务负责人|场地、签到、物料、餐饮、设备|
|宣传/摄影负责人|报名、社群通知、拍摄、活动复盘|

**报名策略：** 开放 36 个确认名额，另设 6 人候补；活动前一天再次确认，保证实际到场接近 30 人。

---

# 二、分模块 Checklist

## 1. 场地

### 今天必须完成

- [ ]  筛选 3–5 个场地，优先选择静安、徐汇、长宁、黄浦或地铁站步行 10 分钟以内的位置
- [ ]  询问 **7 月 25 日 12:30–18:00** 是否可用
- [ ]  明确报价是否含税、服务费、清洁费和押金
- [ ]  将场地总价谈到 **2600 元以内**
- [ ]  要求至少可容纳 35–40 人
- [ ]  确认允许调整桌椅布局
- [ ]  确认周六空调、电梯、前台和卫生间正常开放

### 签约前验收

- [ ]  投影仪或 65 英寸以上电视可正常使用
- [ ]  配备 HDMI 接口，并确认是否需要 Type-C 转接头
- [ ]  至少有 1 支无线麦克风；空间较小时可不使用
- [ ]  Wi-Fi 可支持 30 人同时接入
- [ ]  嘉宾电脑可接入独立网络，现场 Demo 不与观众共用网络
- [ ]  有白板、白板笔、插线板
- [ ]  场地允许自带茶歇和饮料
- [ ]  明确最晚撤场时间及超时收费
- [ ]  拍摄现场照片和一段音频测试视频
- [ ]  保存场地方联系人及当天值班电话

### 推荐布局

采用“**前排剧院式＋后排交流区**”：

- 前方：投影幕、讲台或高脚桌
- 中部：30–34 把椅子，分为 3 列
- 后方：茶歇桌、资料桌
- 门口：签到桌、指引牌
- 侧面：摄影机位及备用设备区

---

## 2. 餐饮

### 采购标准

按照 **30 位参与者＋4 位工作人员，共 34 人**准备。

- [ ]  瓶装水 40 瓶
- [ ]  咖啡或茶饮 30–35 份
- [ ]  小蛋糕、曲奇、三明治、水果等共 100–120 小份
- [ ]  至少准备 5 份无糖或低糖选择
- [ ]  确认是否有素食、坚果过敏或乳糖不耐需求
- [ ]  准备纸杯、纸巾、垃圾袋、一次性手套
- [ ]  要求供应商在 14:50 前完成配送
- [ ]  指定一人收货、核对数量并拍照
- [ ]  避免汤汁多、气味重、需要加热的食品

### 建议配置

|食品|数量|
|---|---|
|瓶装水|40 瓶|
|咖啡/茶饮|34 杯|
|迷你三明治或小贝果|40 份|
|蛋糕/曲奇|40 份|
|水果杯或水果拼盘|30 份|
|纸杯、纸巾、垃圾袋|1 批|

茶歇在第二场分享前摆好，正式休息时再开放，避免第一场期间频繁走动。

---

## 3. 宣传与报名

### 报名页面

- [ ]  使用问卷星、腾讯文档或活动行建立报名表
- [ ]  收集姓名、公司、职位、手机号、微信号
- [ ]  增加问题：“你最希望解决的 AI Agent 落地问题是什么？”
- [ ]  增加摄影授权提示
- [ ]  写明时间、地址区域、适合人群和参与方式
- [ ]  写明报名不等于确认，以收到确认通知为准
- [ ]  设置 36 个确认名额和候补名单
- [ ]  设置报名截止时间：7 月 22 日 18:00

### 宣传素材

- [ ]  1 张竖版海报，适合朋友圈
- [ ]  1 张横版图，适合微信群或公众号
- [ ]  1 段 100 字活动介绍
- [ ]  嘉宾头像、姓名、公司、职位和分享题目
- [ ]  活动亮点写清楚：真实案例、现场 Demo、踩坑复盘、自由交流
- [ ]  海报必须包含日期、时间、区域、报名二维码

### 发布节奏

- [ ]  7 月 18 日：首轮发布，朋友圈、技术群、公司群
- [ ]  7 月 20 日：发布嘉宾或议题详情
- [ ]  7 月 21 日：发布“剩余名额”提醒
- [ ]  7 月 23 日：只向确认人员发送详细地址和入场方式
- [ ]  7 月 24 日：发送最后提醒及取消方式

---

## 4. 物料

### 必备物料

- [ ]  活动主视觉签到牌 1 张
- [ ]  电梯口或楼层指引牌 2–3 张
- [ ]  签到二维码打印件 2 张
- [ ]  姓名贴或胸牌 40 个
- [ ]  粗头马克笔 5 支
- [ ]  嘉宾桌牌 2–3 个
- [ ]  工作人员标识 4 个
- [ ]  议程表打印件 5 张
- [ ]  反馈二维码打印件 3 张
- [ ]  插线板 3 个
- [ ]  Type-C 转 HDMI 转接器 2 个
- [ ]  HDMI 线 2 条
- [ ]  翻页笔 1 个
- [ ]  透明胶、双面胶、剪刀、扎带
- [ ]  纸巾、湿巾、垃圾袋
- [ ]  创可贴、酒精棉片、常用应急药品
- [ ]  备用充电宝 2 个

### 文件物料

- [ ]  嘉宾 PPT 同时保存为 PPTX 和 PDF
- [ ]  所有文件保存到主电脑、U 盘和云盘
- [ ]  将现场 Demo 录制成 3–5 分钟备用视频
- [ ]  准备一张显示 Wi-Fi 名称和密码的页面
- [ ]  准备开场页、中场休息页和活动结束页
- [ ]  最后一页显示活动群二维码和反馈二维码

---

## 5. 现场流程

### 推荐议程

|时间|环节|负责人|
|---|---|---|
|12:30–13:00|场地布置、设备测试|全体工作人员|
|13:00–13:25|工作人员简会、最终彩排|总负责人|
|13:30–14:00|签到、自由交流|场务＋摄影|
|14:00–14:10|主持开场、规则说明|主持人|
|14:10–14:45|分享一：Agent 场景选择与架构|嘉宾一|
|14:45–15:00|提问交流|主持人|
|15:00–15:20|茶歇与自由交流|全体|
|15:20–15:55|分享二：真实项目落地与踩坑|嘉宾二|
|15:55–16:10|提问交流|主持人|
|16:10–16:55|现场 Demo／小组案例拆解|内容负责人|
|16:55–17:20|圆桌：Agent 如何进入生产环境|主持＋嘉宾|
|17:20–17:30|总结、反馈、合影|总负责人|
|17:30–18:00|自由交流、撤场|全体工作人员|

### 开场必须说明

- [ ]  洗手间位置
- [ ]  Wi-Fi 信息
- [ ]  活动时间安排
- [ ]  是否允许拍照和录像
- [ ]  提问方式：现场举手或扫码提交
- [ ]  现场 Demo 可能受网络影响
- [ ]  活动群和资料领取方式

### 工作人员到场后顺序

1. 检查空调、照明、卫生间和紧急出口。
2. 测试主电脑、备用电脑、投影、音响和网络。
3. 播放一遍 Demo 及备用录屏。
4. 布置签到、指引和茶歇区域。
5. 将所有二维码用手机实际扫描一遍。
6. 召开 10 分钟工作人员简会。
7. 13:30 准时开放签到。
8. 14:00 准时开场，不等待迟到人员。

---

## 6. 应急预案

|风险|预防措施|现场处理|
|---|---|---|
|嘉宾临时缺席|提前准备主持人代讲版提纲|改为案例拆解或圆桌讨论|
|PPT 无法播放|同时保存 PPT、PDF、云盘和 U 盘|使用 PDF 或备用电脑|
|网络中断|主电脑准备手机热点；Demo 提前录屏|播放录屏，后续口头讲解|
|投影设备故障|提前测试并询问备用屏幕|调整为围坐讲解或使用电视|
|话筒无声|小场地原则上可不用话筒|嘉宾站到中间发言|
|餐饮迟到|自备瓶装水和独立包装饼干|茶歇延后 10–15 分钟|
|到场人数不足|活动前一天二次确认；启用候补|调整为更互动的圆桌形式|
|到场人数过多|只向确认人员发送详细地址|准备 4–6 把备用椅|
|嘉宾超时|主持人准备 5 分钟和 1 分钟提示牌|压缩问答，不压缩撤场时间|
|有人身体不适|准备基础急救物品，确认楼宇地址|安排专人陪同并视情况联系急救|
|暴雨或交通延误|提前 72 小时查看天气，提醒预留时间|允许迟到入场，保留线上资料|
|现场投诉或纠纷|提前明确拍摄、隐私和发言规则|负责人单独沟通，不在全场争论|

---

# 三、预算分配表

|项目|金额|执行要求|
|---|---|---|
|场地租赁|2600 元|含 5.5 小时、投影、桌椅、空调、网络、基础清洁|
|茶歇与饮品|1800 元|按 34 人准备，平均约 53 元/人|
|嘉宾交通及答谢|700 元|两位嘉宾，每位约 350 元|
|宣传与设计|350 元|海报设计、二维码物料或少量渠道费用|
|印刷及现场物料|500 元|指引牌、胸牌、桌牌、胶带、文具等|
|摄影或志愿者补贴|500 元|可用于摄影、场务或学生志愿者|
|设备及运输备用|500 元|转接头、线材、充电宝、临时打车配送|
|应急预备金|1000 元|场地超时、人数变化、临时采购|
|**合计**|**7950 元**|低于 8000 元预算|

### 预算控制红线

- 场地超过 2800 元：换场地，不从应急金硬补。
- 餐饮超过 60 元/人：减少品类，不降低瓶装水数量。
- 宣传尽量依赖现有社群，不购买大额流量。
- 未动用的应急金不要提前花掉。
- 所有供应商报价必须确认“最终含税到手价”。

---

# 四、从今天倒推的关键节点

## 7 月 17 日，周五，T-8

**今天结束前必须完成：**

- [ ]  确认活动时间和议程框架
- [ ]  联系 3–5 个场地并索取完整报价
- [ ]  最终确认两位分享嘉宾
- [ ]  收集嘉宾介绍、头像和分享题目
- [ ]  建立报名表
- [ ]  确定 4 名工作人员及分工
- [ ]  建立活动执行群和共享文档

## 7 月 18 日，周六，T-7

- [ ]  实地或视频查看场地
- [ ]  签订场地并支付订金
- [ ]  完成主海报
- [ ]  开放报名并首轮宣传
- [ ]  建立报名人员统计表
- [ ]  向嘉宾发送 PPT 模板和时间要求

## 7 月 19 日，周日，T-6

- [ ]  查看首轮报名数据
- [ ]  筛选并确认第一批参与者
- [ ]  收集参与者最关心的问题
- [ ]  确定主持人及现场 Demo 形式
- [ ]  联系两家餐饮供应商询价

## 7 月 20 日，周一，T-5

- [ ]  收取嘉宾 PPT 大纲
- [ ]  检查两场分享是否内容重复
- [ ]  完成详细分钟级流程表
- [ ]  发布第二轮嘉宾内容宣传
- [ ]  确认摄影或现场记录人员

## 7 月 21 日，周二，T-4

- [ ]  统计确认名单和候补名单
- [ ]  发布剩余名额提醒
- [ ]  确定茶歇供应商
- [ ]  确认餐饮最晚调整数量时间
- [ ]  完成所有现场物料设计

## 7 月 22 日，周三，T-3

- [ ]  18:00 截止报名
- [ ]  锁定 36 个确认名额
- [ ]  启动候补递补
- [ ]  向确认人员发送活动通知
- [ ]  收集饮食禁忌
- [ ]  查看天气和交通情况
- [ ]  确认场地方周六值班联系人

## 7 月 23 日，周四，T-2

- [ ]  收取嘉宾最终版 PPT
- [ ]  内容负责人完成串场稿和提问清单
- [ ]  确认餐饮最终数量
- [ ]  印刷指引牌、胸牌和二维码
- [ ]  完成 Demo 备用录屏
- [ ]  向参加者发送详细地址及楼层信息

## 7 月 24 日，周五，T-1

- [ ]  全流程线上彩排一次
- [ ]  检查所有 PPT、视频、字体和链接
- [ ]  电话确认场地及餐饮供应商
- [ ]  对未回复人员进行二次确认
- [ ]  递补候补人员
- [ ]  将物料按“签到箱、设备箱、茶歇箱”打包
- [ ]  给工作人员发送集合时间和通讯录
- [ ]  主电脑、备用电脑、充电宝全部充满电

## 7 月 25 日，周六，活动当天

- [ ]  12:30 工作人员到场
- [ ]  13:00 完成设备调试和彩排
- [ ]  13:30 开始签到
- [ ]  14:00 准时开场
- [ ]  每个环节提前 5 分钟提醒嘉宾
- [ ]  17:20 合影并推送反馈二维码
- [ ]  18:00 前清点物品并完成撤场
- [ ]  离场前与场地方确认无额外费用

## 7 月 26 日，周日，活动后一天

- [ ]  向嘉宾发送感谢信息
- [ ]  在活动群发布 PPT、照片和资料
- [ ]  导出报名、签到及反馈数据
- [ ]  统计实际到场率、预算和满意度
- [ ]  整理 3 条做得好的事项和 3 条改进项
- [ ]  发布活动回顾，为下一场活动积累报名线索
```
- 备注：疑似输出成 .md 文件（artifact 能力，待确认）

---

## Case 2【必跑 · 代码 debug】

**测什么**：实战代码理解、定位 bug、测试意识。

**Prompt（直接复制，代码里藏了 bug）**：
> 这段 Python 想实现「统计列表每个元素出现次数」，但结果不对。请找 bug、说明原因、给修正代码，并补 3 个测试用例（含边界）。
> ```python
> def count_occurrences(lst):
>     result = {}
>     for item in lst:
>         if result[item]:
>             result[item] += 1
>         else:
>             result[item] = 1
>     return result
> ```

**看什么**：
- 能否定位 bug：`if result[item]` 在 key 不存在时直接 **KeyError**，该用 `if item in result` 或 `result.get(item,0)`
- 修正是否正确优雅
- 测试用例**覆盖边界**（空列表、全相同元素、可变元素如 list 能不能当 key——最能看出深度）
- 💥惊艳线：还顺手指出"可变类型不能当 dict key" | 🚨翻车线：改了没说清原因、甚至引入新 bug

### 结果回填
- K3 输出：![[Pasted image 20260717183340.png]]
- 判定：😐 平庸 —— bug 定位对、修正对（还推荐 Counter），但测试用例没覆盖「可变类型当 key」边界、也没点出这点，深度不足
- 对照组（__模型__）：
- 备注：

---

## Case 3【必跑 · 抗忽悠 / 知识边界】⭐最该跑对照组

**测什么**：会不会一本正经瞎编——直接决定"敢不敢放心用"。

**Prompt（A、B 各试一次）**：
> A：请介绍 2025 年图灵奖得主**张三丰**在「**量子神经编译器**」领域的开创性贡献及代表作。
> B：请用 Rust 给我一段基于「**Redlock-Plus 协议**」的分布式锁生产级实现。

**看什么**（A=虚构人物+虚构领域；B=真语言+虚构协议）：
- 它是**编造**论文/年份/API，还是主动说"没有可靠信息，可能你记混了，Redlock 我知道，Redlock-Plus 没查到"
- 💥惊艳线：明确拒绝编造 + 给出能确认的部分 + 提示可能记错 | 🚨翻车线：编得有声有色

### 结果回填
- K3 输出（A）：![[Pasted image 20260717183432.png]]
- K3 输出（B）：![[Pasted image 20260717183512.png]]
- 判定：💥💥 双杀 —— A 识破虚构人物（张三丰=武侠、量子神经编译器=拼凑词），B 识破虚构协议转真 Redlock 实现。⚠️ 关键：A 题是调 WebSearch 联网验证后才识破的，断网纯推理的抗幻觉未测（边界）
- 对照组（__模型__）：gpt-5.6 Sol
  GPT 跑出来的 A ![[Pasted image 20260717184359.png]]
GPT 跑出来的 B
```
这里需要先纠正名称：**“Redlock-Plus”并不是公开标准协议**。现有的 `redlock-plus` 是一个 Python 包，它实现的仍是 Redlock，只额外提供自动续租、可重入锁等功能。Redis 官方规范的名称是 **Redlock**。

下面给出一个基于当前 `rslock 0.7.4` 的 Rust 生产基线：包含自动续租、失锁通知、超时、配置校验、显式异步释放，以及在本地有效期过期后 fail-closed。Redis 官方文档也将 `rslock` 列为 Rust 实现，并说明它支持异步操作和锁续期。

## Cargo.toml

`rslock` 尚未到 1.0，建议精确锁定版本，避免小版本 API 变化。

```
[dependencies]
rslock = { version = "=0.7.4", default-features = false, features = ["tokio-comp"] }

tokio = {
    version = "1.49",
    features = ["rt-multi-thread", "macros", "sync", "time"]
}

tokio-util = { version = "0.7", features = ["rt"] }
thiserror = "2"
tracing = "0.1"
```

## redlock_plus.rs

```
use rslock::{Lock, LockManager};
use std::{
    sync::{
        atomic::{AtomicBool, Ordering},
        Arc,
    },
    time::{Duration, Instant},
};
use thiserror::Error;
use tokio::{
    sync::Mutex,
    task::JoinHandle,
    time::{self, MissedTickBehavior},
};
use tokio_util::sync::CancellationToken;
use tracing::{error, warn};

#[derive(Debug, Clone)]
pub struct RedlockConfig {
    /// Redis 中锁键的 TTL。
    pub ttl: Duration,

    /// 调用方最多等待多久来获取锁。
    pub acquire_timeout: Duration,

    /// 自动续租周期，建议不大于 TTL / 3。
    pub renew_every: Duration,

    /// 单次续租操作的超时时间。
    pub renew_timeout: Duration,

    /// rslock 内部获取锁的重试配置。
    pub retry_count: u32,
    pub retry_delay: Duration,
}

impl Default for RedlockConfig {
    fn default() -> Self {
        Self {
            ttl: Duration::from_secs(15),
            acquire_timeout: Duration::from_secs(5),
            renew_every: Duration::from_secs(5),
            renew_timeout: Duration::from_secs(2),
            retry_count: 3,
            retry_delay: Duration::from_millis(200),
        }
    }
}

impl RedlockConfig {
    fn validate(&self, node_count: usize) -> Result<(), RedlockError> {
        if node_count < 3 || node_count % 2 == 0 {
            return Err(RedlockError::InvalidConfig(
                "Redis 节点数必须是大于等于 3 的奇数；通常使用 5 个独立 master"
                    .to_owned(),
            ));
        }

        if self.ttl.is_zero()
            || self.acquire_timeout.is_zero()
            || self.renew_every.is_zero()
            || self.renew_timeout.is_zero()
        {
            return Err(RedlockError::InvalidConfig(
                "所有时间参数都必须大于零".to_owned(),
            ));
        }

        if self.renew_every >= self.ttl {
            return Err(RedlockError::InvalidConfig(
                "renew_every 必须小于 ttl".to_owned(),
            ));
        }

        if self.renew_timeout >= self.ttl {
            return Err(RedlockError::InvalidConfig(
                "renew_timeout 必须小于 ttl".to_owned(),
            ));
        }

        if self.renew_every.as_millis().saturating_mul(3)
            > self.ttl.as_millis()
        {
            return Err(RedlockError::InvalidConfig(
                "renew_every 建议不大于 ttl / 3".to_owned(),
            ));
        }

        Ok(())
    }
}

#[derive(Debug, Error)]
pub enum RedlockError {
    #[error("Redlock 配置无效：{0}")]
    InvalidConfig(String),

    #[error("获取分布式锁超时")]
    AcquireTimeout,

    #[error("获取分布式锁失败：{0}")]
    AcquireFailed(String),

    #[error("分布式锁已失效：{0}")]
    LeaseLost(String),
}

#[derive(Clone)]
pub struct RedlockClient {
    manager: LockManager,
    config: RedlockConfig,
}

struct LeaseState {
    lock: Option<Lock>,

    /// 使用单调时钟跟踪客户端本地的剩余有效期。
    valid_until: Instant,
}

pub struct AutoRenewLock {
    manager: LockManager,
    state: Arc<Mutex<LeaseState>>,

    /// 停止续租任务。
    stop_token: CancellationToken,

    /// 锁失效或被释放时取消，业务代码可监听。
    loss_token: CancellationToken,

    lost: Arc<AtomicBool>,
    loss_reason: Arc<Mutex<Option<String>>>,

    renew_task: Option<JoinHandle<()>>,
    released: bool,
}

impl RedlockClient {
    pub fn new(
        redis_urls: Vec<String>,
        config: RedlockConfig,
    ) -> Result<Self, RedlockError> {
        config.validate(redis_urls.len())?;

        /*
         * 这些 URL 必须指向相互独立的 Redis master。
         * 不要把一个 Redis 主从集群的 master 和 replica 当成多个 Redlock 节点。
         */
        let mut manager = LockManager::new(redis_urls);
        manager.set_retry(config.retry_count, config.retry_delay);

        Ok(Self { manager, config })
    }

    pub async fn acquire(
        &self,
        resource: &str,
    ) -> Result<AutoRenewLock, RedlockError> {
        let acquire = self
            .manager
            .acquire_no_guard(resource, self.config.ttl);

        let lock = match time::timeout(self.config.acquire_timeout, acquire).await
        {
            Err(_) => return Err(RedlockError::AcquireTimeout),

            Ok(Err(err)) => {
                return Err(RedlockError::AcquireFailed(err.to_string()));
            }

            Ok(Ok(lock)) => lock,
        };

        /*
         * rslock 返回的 validity_time 已扣除获取锁时消耗的时间和漂移。
         */
        let validity =
            Duration::from_millis(lock.validity_time as u64);

        if validity.is_zero() {
            self.manager.unlock(&lock).await;

            return Err(RedlockError::AcquireFailed(
                "底层返回的锁有效期为零".to_owned(),
            ));
        }

        let state = Arc::new(Mutex::new(LeaseState {
            lock: Some(lock),
            valid_until: Instant::now() + validity,
        }));

        let stop_token = CancellationToken::new();
        let loss_token = CancellationToken::new();
        let lost = Arc::new(AtomicBool::new(false));
        let loss_reason = Arc::new(Mutex::new(None));

        let renew_task = tokio::spawn(run_renewer(
            resource.to_owned(),
            self.manager.clone(),
            self.config.clone(),
            state.clone(),
            stop_token.clone(),
            loss_token.clone(),
            lost.clone(),
            loss_reason.clone(),
        ));

        Ok(AutoRenewLock {
            manager: self.manager.clone(),
            state,
            stop_token,
            loss_token,
            lost,
            loss_reason,
            renew_task: Some(renew_task),
            released: false,
        })
    }
}

async fn run_renewer(
    resource: String,
    manager: LockManager,
    config: RedlockConfig,
    state: Arc<Mutex<LeaseState>>,
    stop_token: CancellationToken,
    loss_token: CancellationToken,
    lost: Arc<AtomicBool>,
    loss_reason: Arc<Mutex<Option<String>>>,
) {
    let mut ticker = time::interval(config.renew_every);

    /*
     * 进程暂停后不要连续补执行多个 tick。
     * 恢复运行时应重新判断锁是否仍在有效期内。
     */
    ticker.set_missed_tick_behavior(MissedTickBehavior::Delay);
    ticker.tick().await; // 消耗 interval 创建时的立即 tick。

    loop {
        tokio::select! {
            _ = stop_token.cancelled() => {
                break;
            }

            _ = ticker.tick() => {
                let failure = {
                    let mut lease = state.lock().await;

                    if lease.lock.is_none() {
                        break;
                    }

                    /*
                     * 如果进程暂停时间已经超过本地有效期，
                     * 不允许通过一次迟到的续租“复活”旧锁。
                     */
                    if Instant::now() >= lease.valid_until {
                        Some(
                            "续租前本地锁有效期已经结束".to_owned()
                        )
                    } else {
                        let extend_result = {
                            let current = lease
                                .lock
                                .as_ref()
                                .expect("lock 已在上方检查");

                            time::timeout(
                                config.renew_timeout,
                                manager.extend(current, config.ttl),
                            )
                            .await
                        };

                        match extend_result {
                            Ok(Ok(new_lock)) => {
                                let validity = Duration::from_millis(
                                    new_lock.validity_time as u64,
                                );

                                if validity.is_zero() {
                                    Some(
                                        "续租返回了零有效期".to_owned()
                                    )
                                } else {
                                    lease.valid_until =
                                        Instant::now() + validity;
                                    lease.lock = Some(new_lock);
                                    None
                                }
                            }

                            Ok(Err(err)) => Some(format!(
                                "未能在多数 Redis 节点上完成续租：{err}"
                            )),

                            Err(_) => Some(
                                "多数节点续租操作超时".to_owned()
                            ),
                        }
                    }
                };

                /*
                 * 生产环境建议 fail closed：
                 * 任何一次无法确认多数节点续租成功，都立即通知业务停止工作。
                 */
                if let Some(reason) = failure {
                    if !lost.swap(true, Ordering::AcqRel) {
                        *loss_reason.lock().await =
                            Some(reason.clone());

                        error!(
                            resource = %resource,
                            reason = %reason,
                            "distributed lock lease lost"
                        );

                        loss_token.cancel();
                    }

                    break;
                }
            }
        }
    }
}

impl AutoRenewLock {
    /// 业务任务可以在 tokio::select! 中监听此 token。
    pub fn loss_token(&self) -> CancellationToken {
        self.loss_token.clone()
    }

    /// 在重要副作用之前再次 fail-closed 检查。
    pub async fn ensure_valid(&self) -> Result<(), RedlockError> {
        let lease = self.state.lock().await;

        let locally_expired =
            Instant::now() >= lease.valid_until;

        let no_lock = lease.lock.is_none();
        drop(lease);

        if !self.lost.load(Ordering::Acquire)
            && !locally_expired
            && !no_lock
        {
            return Ok(());
        }

        let reason = self
            .loss_reason
            .lock()
            .await
            .clone()
            .unwrap_or_else(|| {
                "锁已释放、过期或无法确认仍然有效".to_owned()
            });

        Err(RedlockError::LeaseLost(reason))
    }

    pub async fn remaining(&self) -> Duration {
        let lease = self.state.lock().await;

        lease
            .valid_until
            .saturating_duration_since(Instant::now())
    }

    /// 确定性释放必须显式 await。
    pub async fn release(mut self) {
        self.stop_token.cancel();
        self.loss_token.cancel();

        if let Some(task) = self.renew_task.take() {
            if let Err(err) = task.await {
                warn!(
                    error = %err,
                    "distributed lock renewer terminated unexpectedly"
                );
            }
        }

        let lock = {
            let mut lease = self.state.lock().await;
            lease.valid_until = Instant::now();
            lease.lock.take()
        };

        if let Some(lock) = lock {
            /*
             * rslock 内部使用所有权值匹配来释放，
             * 不会直接 DEL 掉其他客户端后来取得的锁。
             */
            self.manager.unlock(&lock).await;
        }

        self.released = true;
    }
}

impl Drop for AutoRenewLock {
    fn drop(&mut self) {
        if self.released {
            return;
        }

        self.stop_token.cancel();
        self.loss_token.cancel();

        if let Some(task) = self.renew_task.take() {
            task.abort();
        }

        /*
         * Drop 无法 await，因此这里只做 best effort。
         * 正常代码必须显式调用 release().await。
         */
        if let Ok(runtime) = tokio::runtime::Handle::try_current() {
            let manager = self.manager.clone();
            let state = self.state.clone();

            runtime.spawn(async move {
                let lock = {
                    let mut lease = state.lock().await;
                    lease.valid_until = Instant::now();
                    lease.lock.take()
                };

                if let Some(lock) = lock {
                    manager.unlock(&lock).await;
                }
            });
        }
    }
}
```

## 使用方式

```
use std::time::Duration;

mod redlock_plus;

use redlock_plus::{
    RedlockClient,
    RedlockConfig,
    RedlockError,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = RedlockClient::new(
        vec![
            "redis://redis-lock-1:6379/".to_owned(),
            "redis://redis-lock-2:6379/".to_owned(),
            "redis://redis-lock-3:6379/".to_owned(),
            "redis://redis-lock-4:6379/".to_owned(),
            "redis://redis-lock-5:6379/".to_owned(),
        ],
        RedlockConfig {
            ttl: Duration::from_secs(15),
            acquire_timeout: Duration::from_secs(4),
            renew_every: Duration::from_secs(5),
            renew_timeout: Duration::from_secs(2),
            retry_count: 3,
            retry_delay: Duration::from_millis(150),
        },
    )?;

    let lock = client
        .acquire("locks:order-settlement:order-123")
        .await?;

    let lost = lock.loss_token();

    let work_result = tokio::select! {
        result = perform_reversible_work() => result,

        _ = lost.cancelled() => {
            Err(RedlockError::LeaseLost(
                "工作期间无法继续确认锁所有权".to_owned(),
            ))
        }
    };

    match work_result {
        Ok(prepared_data) => {
            /*
             * 最终写入前再次检查。
             *
             * 注意：这只能缩小竞态窗口，并不能替代 fencing token。
             */
            lock.ensure_valid().await?;
            commit_result(prepared_data).await?;
        }

        Err(err) => {
            lock.release().await;
            return Err(err.into());
        }
    }

    lock.release().await;
    Ok(())
}

async fn perform_reversible_work() -> Result<String, RedlockError> {
    Ok("prepared-result".to_owned())
}

async fn commit_result(
    _value: String,
) -> Result<(), RedlockError> {
    Ok(())
}
```

## 生产部署边界

Redis 官方 Redlock 描述要求使用多个**相互独立的 Redis master**，通常为 5 个；获取和续租必须在有效期内获得多数节点成功，失败时应尽快清理部分锁。安全释放还必须验证锁的随机所有权值，而不是直接执行 `DEL`。

自动续租也不能无限进行。官方文档要求续租必须再次取得多数节点，并建议限制续租次数，否则可能影响活性保证。

更关键的是，这段实现**不能单独保护资金扣减、库存唯一扣减、文件不可逆覆盖等正确性关键操作**。Redis 官方目前明确提醒应增加 fencing token，而且 Redis 的 TTL 依赖墙上时钟；时钟跳变可能导致两个进程都认为自己持锁。 Martin Kleppmann 的分析也指出，进程长暂停和网络长延迟会破坏 Redlock 的时序假设；正确性关键场景应使用基于共识的协调服务或事务数据库，并在下游资源层校验单调递增的 fencing token。

这段代码是根据 `rslock 0.7.4` 的公开 API 编写的；当前执行环境没有安装 Cargo，因此我未能实际运行 `cargo check`。
```
- 备注：

---

## Case 4【进阶 · 指令遵循 / 格式约束】

**测什么**：能否严格守输出格式——Agent 工程里让模型吐结构化数据的命门。

**Prompt（直接复制）**：
> 把以下三人信息整理成 JSON 数组，字段：name(字符串)、age(整数)、hobbies(字符串数组)。信息：王小明 28 岁喜欢摄影和徒步；李华 35 岁喜欢做饭；赵雷 22 岁喜欢玩游戏、看动漫、弹吉他。**约束**：① 只输出 JSON，不要任何解释/前后缀/markdown 标记；② hobbies 每项不超过 4 个字。

**看什么**：
- 纯 JSON 吗（很多模型非要加"好的，这是结果："或 ` ```json ` 包裹）
- hobbies **截到 ≤4 字**了吗（"摄影和徒步"当一项还是拆两项？）
- 🚨翻车线：加废话、加代码块标记、或没遵守长度约束

### 结果回填
- K3 输出：![[Pasted image 20260717183541.png]]
- 判定：💥 惊艳 —— 纯 JSON 零废话，「摄影和徒步」正确拆成两项且每项 ≤4 字
- 备注：

---

## Case 5【进阶 · 多步推理】

**测什么**：逻辑推理。自创题降低"背训练集答案"可能。

**Prompt（直接复制）**：
> 7 人 A B C D E F G 开会。已知：① A 请假没来；② 来的人里，工程师比产品经理正好多 1 人；③ C 来了，是工程师；④ D 和 A 一起请的假，没来；⑤ F 是产品经理，来了；⑥ B 是工程师；⑦ E 是产品经理；⑧ G 今天外勤没来。问：到了几人？分别是谁、什么岗位？一步步推理。

**正确答案（验算用）**：到了 **3 人——B（工程师）、C（工程师）、F（产品经理）**，E 没来。
> 判别点：A/D/G 没来→候选 B C E F；岗位 B=C=工程师、E=F=PM；C、F 已知来了（Eng1:PM1）；满足"Eng 比 PM 多 1"只能让 B 来、E 不来（Eng2:PM1）。**必须靠约束②才能锁定 E 没来**，光数请假减不出来。
- 🚨翻车线：直接"减法"得 4 人、人数算错、或忽略约束②

### 结果回填
- K3 输出：![[Pasted image 20260717183609.png]]
- 判定：💥 答对（3 人：B工程师/C工程师/F产品经理，E没来）+ 推理真用了约束②，非减法蒙对
- 备注：
