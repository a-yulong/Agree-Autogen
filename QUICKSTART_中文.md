# 运行AGREE-AutoGen

在Windows x64下安装Python 3.12，打开PowerShell，在仓库根目录执行[安装命令](README.md#installation)。

## 查看实验结果

[实验汇总](results/README.md)列出了15组配置的校验结果、运行时间和词元用量。点击配置名称可以查看459条逐例记录，也可以[按编号查找案例](results/cases/README.md)。[Case003](results/cases/Case003/)把同一需求下各组生成的代码放在一起，点配置名称就能打开。实验使用的需求和AADL源码保存在各自的案例目录里。当前数据集已经修订，核对结果时请使用案例目录中的原始输入。

## 查看输入

每个案例只有两个TXT文件。[Case013的需求](data/benchmark/cases/Case013/Case013_Req.txt)要求水平和垂直距离同时等于10.0时发出请求。[对应的AADL源码](data/benchmark/cases/Case013/Case013_Base.txt)给出了SA_Monitor的两个距离输入和布尔输出saRequested。

以下命令检查文件路径、复制输入并生成配置报告。运行时不会调用大模型或启动校验器。

```powershell
$case = "data/benchmark/cases/Case013"
python scripts/run_files.py --requirement "$case/Case013_Req.txt" --aadl "$case/Case013_Base.txt" --output-dir outputs/check/Case013 --dry-run
```

## 生成契约

按[运行说明](README.md#generate-a-contract)配置模型服务、JDK 17、OSATE和AADL Inspector，构建AGREE校验器。程序从当前进程读取环境变量。

```powershell
$case = "data/benchmark/cases/Case013"
python scripts/run_files.py --requirement "$case/Case013_Req.txt" --aadl "$case/Case013_Base.txt" --output-dir outputs/E2/Case013 --setting E2
```

E2依次完成需求分析、模型分析、契约生成、契约集成、校验与修复。[实验配置表](experiments/README.md)列出了各组启用的模块。

同一案例在不同配置下分别使用独立的输出目录。打开`report.json`查看运行状态，在`Case013/Report/`查看各阶段输出。报告分别记录模型是否通过校验、输出中是否包含AGREE声明。字段含义见[运行报告](docs/result_schema.md)。
