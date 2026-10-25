# 评分与证据

## 证据最小单元

每张经人工或模型核验的任务卡包含 task_id、chain_id、category、goal、original_constraints、delivery、next_feedback、feedback_kind、score、attribution、confidence、status、evidence_refs、learning。证据定位至少包含源文件、源文件 SHA-256、thread_id、turn_id、message_id（没有 ID 时使用 item_index 并标记不稳定）。

先以交付为候选单位，之后合并同一逻辑任务的续接链。保留失败交付和最终恢复两种事实；最后满意不能抹去先前返工，也不能因为曾经返工把最终成功计为失败。下一条用户指令只是优先检查的证据，可能是验收、阶段批准、新需求、环境故障或无关任务。用户把最终结果转入新聊天验收时，可使用跨聊天证据，但必须说明链路。

| 分值 | 条件 | 限制 |
|---|---|---|
| +2 | 明确首次交付验收，且相关真实使用路径有证据 | 不用助手自述替代验收 |
| +1 | 明确接受交付或批准某个阶段，但验证有限 | “按方案开始”只肯定方案阶段 |
| 0 | 用户明确指出结果有好有坏，尚不能整体接受 | 未知不能填 0 |
| -1 | 有证据表明交付遗漏或违背此前已知要求 | 区分环境原因和模型责任 |
| -2 | 同一已知要求在修正后仍反复未满足 | 必须列出至少两轮相关失败证据 |
| null | 没有反馈、反馈模糊、新任务或证据不足 | 不计入满意率分母 |

这是序数量表，不是精密质量测量。先保存 feedback_kind 和归因，再赋分。归因可取 agent、user_change、environment、mixed、unknown。新增字体大小、审美方向或业务范围属于需求变化；它们可产生流程建议，不自动成为负分。用户直接澄清原来已写明的约束则可支持负分。

如报告反馈比例，同时列出总任务数、已反馈数、未知数、合并链方法、时间范围和纳排规则。不把多标签、重复导出、工具调用数量、单条 token 事件当任务数。高频结论需多个独立任务证据；同一事故复现只是一条链。

## 索引脚本输入

Python 3.10+，仅标准库。输入目录下的 *.json 为显式快照（不递归读取其他目录）：

    {
      "thread": {"id": "example-thread", "title": "Example"},
      "captured_at": "2026-01-03T12:00:00+00:00",
      "export_scope": "User messages and final assistant messages; tool traces omitted",
      "page": {"hasMore": false},
      "turns": [{
        "id": "example-turn", "startedAt": "2026-01-02T10:00:00+00:00",
        "completedAt": "2026-01-02T11:00:00+00:00",
        "items": [
          {"id":"u1","type":"userMessage","content":[{"type":"text","text":"Build an index"}]},
          {"id":"a1","type":"agentMessage","phase":"final_answer","text":"Index created"}
        ]
      }]
    }

startedAt/completedAt 支持 Unix 秒、Unix 毫秒或含时区的 ISO 字符串。脚本按回合时间区间与 [start,end) 的交集筛选；消息没有独立时间，因此窗口边界不是精确消息切分。开放回合使用 captured_at 作为区间末端，并标记未完成；时间缺失保留并标未知。hasMore、源导出范围和摘要截断分别记录，不把页面完整误称为工具轨迹完整。跨窗口的下一条反馈仅作为上下文，标记是否在范围内。

    python scripts/build_index.py --input ./snapshots --out ./run/index-2026-01 --start 2026-01-01T00:00:00+08:00 --end 2026-01-04T00:00:00+08:00

输出目录必须不存在；写完所有文件后才写 status=complete 的 manifest.json。每个被来源工具标为最终回复的消息产生一张候选卡（其中可能混有澄清问题，必须语义排除）；没有最终回复的回合保留一张开放卡。卡片存用户要求摘要、交付摘要和下一条用户消息及其定位，score 始终为 null、status 为 unreviewed，必须后续语义核验。默认 `--path-mode relative` 只写快照文件名，不写本机绝对路径；确需绝对定位时才用 `--path-mode absolute`，这种输出更不适合分享。`context_messages` 保存被识别为注入上下文的消息，`requests` 只保留真实用户要求；文本为空的消息不计入卡片。

被识别为 `AGENTS.md` 指令、环境上下文或指令包装的消息会保存在卡片的 `context_messages`，不作为 `requests` 中的用户目标。助手最终回复以 `?` 或 `？` 结尾时，卡片会标记 `delivery_looks_like_question`，这只能提示复核，不能自动判定为澄清问题。

卡片同时提供 `last_user_message`，它是交付前最后一条真实用户要求，供快速定位当前任务；完整要求仍在 `requests` 和原文定位中。摘要被截断时会追加提示，不能把该文本当作完整约束。

相同 thread_id/turn_id 的相同内容去重。开放回合的有效区间末端取自 captured_at，因此采集时间不同也视为冲突；已完成回合使用 completedAt，单独改变采集时间不影响去重。同 ID 的内容或有效区间末端冲突立即停止，不任意选最新版本。同文本不同 ID 保留；同消息 ID 内容冲突也停止。使用一份明确截止的最新快照替换旧输入，或另开运行目录处理冲突。快照不含工具细节时，应按 evidence_refs 回源，不能凭截断摘要下高置信结论。

脚本不会抓取历史、修改原文、调用模型、计算满意率或估算节省比例；数据范围与脱敏由调用者负责。输出含原始对话摘要和来源哈希，可能仍有私人信息，不能进入公开包。

## 输入校验与反馈顺序

thread.title 可省略（默认空字符串）；提供时必须是字符串，null、数字或对象都会被拒绝。消息 text 必须是字符串；content 必须是列表，列表成员必须是带非空字符串 type 的对象，type=text 时必须有字符串 text。合法的非文本块不会进入文本摘要，数量记录在 quality.json 的 ignored_nontext_content_blocks 中；这不是对图像或附件内容的语义分析。

字段校验和输出序列化在创建输出目录之前完成。非法输入返回退出码 2，不留下输出目录。磁盘写入等 I/O 故障仍可能留下不完整目录；只有 manifest.json 存在且 status=complete 才表示全部写入成功。

feedback_order_basis 说明反馈关联依据：same_turn_item_order 表示同回合消息顺序；turn_start_order 表示跨回合按已知且不重复的开始时间排序；unknown_turn_order 表示该线程有缺失或相同的开始时间，跨回合反馈保留 null；no_followup 表示未找到后续消息；no_delivery 表示没有最终回复。quality.json 的 ambiguous_order_threads 列出顺序不确定的线程。此时仍保留任务卡和同回合的后续消息，不以排序用的占位值推断真实先后。
