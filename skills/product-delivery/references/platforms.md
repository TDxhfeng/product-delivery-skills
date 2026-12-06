# 手机端与网页适配

本包支持这些平台的流程分派与检查表，不代表已经在所有平台完成构建、真机或商店验证。选择平台后才检查相应环境，不为网页项目安装手机 SDK。

## 先决定范围

明确手机首发系统、网页用途（官网/后台/用户端）、服务端、设备能力、离线与同步、身份与支付、发布地区及维护预算。没有关键能力证据时先做小样，不先锁框架。多端可以共享接口和设计变量，但不承诺所有 UI 或原生能力都能复用。

| 平台 | Skills | 工具与验收 | 缺少时怎么办 |
|---|---|---|---|
| Web | frontend-design；React/Next.js 补 senior-frontend、senior-qa；webapp-testing | 所选框架构建、单元/接口测试、Playwright、桌面与移动视口、键盘和无障碍 | 使用项目锁文件安装依赖；浏览器按实际测试栈安装，不混用 Python 与 Node 的浏览器缓存 |
| 后端 | senior-backend、senior-security | 实际语言的测试与静态检查、API、数据库迁移、权限、备份恢复 | 明确运行时与隔离数据库；不使用生产账号做测试 |
| React Native / Expo | vercel-react-native-skills；iOS/Android 发布补 mobile-release | Node 与项目包管理器、对应平台 SDK、原生构建、设备 UI 测试 | 先核对框架与原生插件版本；不能只验证 JS 测试就声称 App 通过 |
| Flutter | 通用架构/TDD；官方 Flutter Agent 插件按需接入 | Flutter/Dart SDK、analyze、test、integration_test、各平台构建与设备测试 | 官方安装流程；可选 Dart/Flutter MCP；官方插件当前版本在安装时确认 |
| 原生 iOS | senior-architect、TDD、apple-hig-expert、mobile-release | macOS/Xcode、Swift、XCTest/XCUITest、模拟器、真机与签名 | Windows 可以做方案和源码，但原生构建/签名需可用的 Mac 或获授权构建服务；禁止伪造本地构建结果 |
| 原生 Android | senior-architect、TDD、mobile-release | Android SDK/JDK、项目 Gradle Wrapper、Kotlin/Java、单元与 instrumentation 测试、adb/设备 | 先核对项目 JDK、Gradle 与 SDK 契约；按官方渠道安装，保留许可证确认给用户 |
| HarmonyOS | senior-architect、TDD；按官方资料执行 | DevEco Studio、对应 HarmonyOS SDK、ArkTS/ArkUI、项目构建与测试、设备、签名 | 先区分目标 HarmonyOS 与 OpenHarmony，不把 Android 包或第三方移植直接算作支持；缺环境列未验证 |

## 手机必查项

- 交互：系统返回、手势、触控区域、键盘遮挡、安全区域、字体放大、读屏。
- 状态：加载、空态、失败、拒绝授权、登录过期、弱网、离线、重试、重复提交。
- 生命周期：前后台、锁屏、进程被回收、状态恢复、深链接与通知入口。
- 质量：启动、卡顿、崩溃、内存、耗电、目标设备覆盖；按产品特点确定预算，不虚构统一性能数值。
- 数据：同步冲突、缓存边界、权限、敏感存储、升级迁移与旧版本 API 兼容。
- 发布：签名、隐私声明、第三方 SDK、测试账号、截图与商店材料。实际发布时核查最新平台要求，不将 Skill 中的旧规则当最终依据。

## 官方资料

- [Apple 开发文档](https://developer.apple.com/documentation/) 与 [HIG](https://developer.apple.com/design/human-interface-guidelines/)
- [Android 开发与安装](https://developer.android.com/studio) 与 [质量指南](https://developer.android.com/docs/quality-guidelines/core-app-quality)
- [React Native 环境](https://reactnative.dev/docs/set-up-your-environment)
- [Flutter 安装](https://docs.flutter.dev/install) 与 [AI 工具](https://docs.flutter.dev/ai/get-started)
- [HarmonyOS 开发文档](https://developer.huawei.com/consumer/cn/doc/)

优先读取项目实际版本对应的文档。只有当前环境能执行并有结果的能力才写为已验证。
