---
name: ui
description: 设计、实现或评审 Web、Flutter 与原生界面。适合新页面、视觉改版、交互设计及按截图改进现有界面。
---

# 界面设计

从真实内容和人在这个场景里要做的事出发。结合用户参考和已有品牌，自主决定画面的重点、构图、字体、色彩、素材与交互。优先把最有辨识度的内容做具体。用户给了参考时，分清要复现的细节和允许发挥的部分。

新设计可以探索适合这个产品的表达。局部修整沿用周边组件和习惯，保留无关区域与已有操作。只要求评审时，指出位置、影响和改法，保持只读。

实现后查看实际渲染，用有代表性的内容在目标尺寸走一遍关键操作，无法渲染时说明原因。根据看到的效果继续打磨。检查内容遮挡、触控、真实业务状态与错误恢复。关键操作应支持键盘与读屏，焦点清楚、控件有可访问名称，状态不能只靠颜色区分。说明实际看过、操作过和仍未验证的部分。

## 遇到具体问题再查

- [参考图、排版与渲染差异](references/visual-refinement.md)
- [批量操作、表单与数据比较](references/design-b-end.md)
- [手机触控、键盘与手势冲突](references/design-mobile.md)
- [桌面窗口、输入法与流式阅读](references/design-desktop-agent.md)
- [过渡中断与减少动态效果](references/design-native-motion.md)

改编自 [Tw93 / Waza](https://github.com/tw93/Waza/tree/main/skills/ui)，保留 [MIT 版权声明](LICENSE)。
