# 触控、输入与滚动

- 小图标检查实际命中范围和相邻误触。可参考 iOS 44 × 44 pt、Android 48 × 48 dp，按设备与无障碍要求核验。关键手势给出可发现的替代入口。
- 检查系统手势、轮播、列表和浮层分别在哪个方向、哪个边界接管拖动。保护系统返回和未保存输入。关闭浮层时，同一次抬手不应点到底层，返回后恢复阅读位置。
- 软键盘遮挡时核对实际可见区域、滚动容器及安全区由谁负责，排除重复避让。打开和收起后检查焦点、错误提示和提交动作。保留缩放、粘贴、自动填充及验证码前导零。
- 在目标容器复查。只在移动浏览器或 WebView 出现的触控、视口和滚动问题可查 [手机网页排障](../../mobile-native/SKILL.md)。桌面模拟无法验证系统手势或真实键盘。

改编自 Ludi 的 [移动端规范及详细参考](https://github.com/Ludi-Herry/mobile-design-system-skill/tree/093c88e90265e2b43efbca88c00800321abb2461/references)。上游 [React 模板](https://github.com/Ludi-Herry/mobile-design-system-skill/tree/093c88e90265e2b43efbca88c00800321abb2461/templates)可用于对照结构。[MIT 许可证](../LICENSE-LUDI)。

触控尺寸另与 [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/buttons) 和 [Android 无障碍指南](https://developer.android.com/guide/topics/ui/accessibility/apps) 核对。
