# 6.10.10，2025-08-21

## 版本概要

发布 JindoSDK 6.10.10 正式版的功能

### 介绍

- JindoSDK 更新 [6.10.10 的 Maven 仓库](oss-maven.md) 和 [下载地址](jindodata_download.md)。
- 修复向量读读取 oss appendable 对象时可能导致 crash 的问题。
- 支持 hadoop 3.4.x 版本。
- 修复使用域名访问 jindoauth 时遇域名解析失败可能hang住的问题。
- 修复使用 ECS 自定义角色名角色免密时的竞态问题。
- 修复使用 JindoCache 读取文件时底层文件发生修改时的一些问题。