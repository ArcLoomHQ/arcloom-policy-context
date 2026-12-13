# arcloom-policy-context

`policy-context` 消费 `policy.search@1`。检索命中时给本轮上下文追加一条带资料编号的反馈。可与提供同一服务的任意插件组合。

## 安装和验证

Python 3.9+。在当前仓库根目录运行。下列命令假设依赖仓库已按原名检出到同级目录。

```shell
python -m pip install ../arcloom .
python -m unittest discover -s tests -v
```

[ArcLoom 核心](https://github.com/LittleBlacky/arcloom)
