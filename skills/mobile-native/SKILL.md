---
name: mobile-native
description: 排查手机网页、H5、PWA 和 WebView 特有的触控、滚动、视口、安全区与软键盘问题。原生 Flutter 或 Android 界面设计用 ui。
---

# 手机网页排障

核对设备、浏览器或内嵌容器，以及出问题的手势和页面状态。在目标环境重现，按症状查 [浏览器处理方法](references/browser-fixes.md)。

- 触摸延迟或悬停残留，查输入能力与控件反馈。
- 键盘遮挡或高度跳动，比较可见视口、布局视口与安全区。
- 滚动和手势冲突，找出谁接管了哪个方向的动作。

优先局部修正，保留缩放、选文、焦点和混合输入能力。验证原操作及相邻正常行为，说明依据来自真机、模拟或静态检查。

改编自 [emilkowalski/skills](https://github.com/emilkowalski/skills) 的 mobile-native。
