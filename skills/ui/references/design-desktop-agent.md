# 桌面与会话界面

- 自绘标题栏区分可拖动区域和按钮、输入框。检查最小窗口、系统缩放与分栏拖动后的焦点、快捷键和可操作空间。阴影丢失时查裁切祖先和物理窗口边界，调整层级无法突破裁切。
- 中文输入法选词时回车不应发送。核对组合输入事件顺序，只有在目标内核复现伴生回车后才考虑拦截，并复查紧接着的正常发送、换行。
- 流式输出在贴近底部时跟随，用户上翻后保持阅读锚点。复查图片加载、折叠、切换会话和回到底部。
- 对齐当前对象、草稿、附件、授权与实际回执。区分预览和保存、请求停止和已经停止。窗口或会话切换后，迟到结果仍归原任务。
- 桌面外壳的拖拽、输入法、透明窗口和多窗口焦点需要目标运行时证据。排查裁切时可参考上游 [clip-audit.js](https://github.com/Ludi-Herry/desktop-agent-ui/blob/5ee4fea59c279965e1a6b4b967d23d302a583dcc/scripts/clip-audit.js)，矩形估算仍需与实际画面核对。

改编自 [Desktop Agent UI 的工程参考](https://github.com/Ludi-Herry/desktop-agent-ui/tree/5ee4fea59c279965e1a6b4b967d23d302a583dcc/references)。复刻 Claude 桌面风格时再查上游 [Open Claude UI 手册导读](https://github.com/Ludi-Herry/desktop-agent-ui/blob/5ee4fea59c279965e1a6b4b967d23d302a583dcc/references/open-claude-manual.md)。[MIT 许可证](../LICENSE-DESKTOP-AGENT-UI)。
