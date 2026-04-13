# 项目 NumPy 知识详解

本项目使用 NumPy 进行数据处理和数学运算，以下是所用到的核心知识点。

---

## 目录

1. [数组创建](#一数组创建)
2. [数学函数](#二数学函数)
3. [随机数生成](#三随机数生成)
4. [多项式运算](#四多项式运算)
5. [数组拼接](#五数组拼接)

---

## 一、数组创建

### `np.array()` - 从列表创建数组

```python
values = np.array([45, 30, 25, 15, 20])
sizes = np.array([35, 25, 20, 12, 8])
```

将 Python 列表转换为 NumPy 数组，这是最基础的数组创建方式。

### `np.linspace()` - 等差数列

```python
# 生成 0 到 10 之间均匀分布的 100 个点
x = np.linspace(0, 10, 100)

# 用于绘制平滑曲线
y1 = np.sin(x)
y2 = np.cos(x)
```

| 参数 | 说明 |
|------|------|
| start | 起始值 |
| stop | 结束值 |
| num | 元素个数 |

---

## 二、数学函数

### 三角函数

```python
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
```

| 函数 | 说明 |
|------|------|
| `np.sin(a)` | 正弦 |
| `np.cos(a)` | 余弦 |
| `np.tan(a)` | 正切 |

### 数学运算

```python
# 数组运算
y = x * 2 + np.random.randn(n) * 0.5  # 标量与数组的广播运算

# 沿轴求和
np.sum(values)  # 总和
np.mean(data)    # 均值
```

---

## 三、随机数生成

### `np.random.randn()` - 标准正态分布

```python
np.random.seed(42)  # 设置种子，保证可复现
n = 100
x = np.random.randn(n)  # 生成 100 个标准正态分布随机数
```

生成服从标准正态分布（均值=0，标准差=1）的随机数。

### `np.random.normal()` - 正态分布

```python
np.random.seed(42)
data = np.random.normal(loc=170, scale=10, size=1000)
```

| 参数 | 说明 |
|------|------|
| loc | 均值（中心位置） |
| scale | 标准差 |
| size | 输出形状 |

### `np.random.rand()` - 均匀分布

```python
matrix = np.random.rand(8, 8)  # 0-1 均匀分布的 8x8 矩阵
```

---

## 四、多项式运算

### `np.polyfit()` - 多项式拟合

```python
z = np.polyfit(x, y, 1)  # 一次多项式（线性）拟合
```

| 参数 | 说明 |
|------|------|
| x, y | 数据点 |
| deg | 多项式次数 |

返回拟合多项式的系数。

### `np.poly1d()` - 多项式函数

```python
z = np.polyfit(x, y, 1)
p = np.poly1d(z)
plt.plot(x, p(x), "r--")  # 绘制拟合线
```

将系数转换为可直接调用的多项式函数。

---

## 五、数组拼接

### `np.concatenate()` - 沿指定轴拼接

```python
values = np.array([85, 72, 68, 90, 75, 88])
values = np.concatenate((values, [values[0]]))  # 首尾相连形成闭环

angles = np.linspace(0, 2*np.pi, 6, endpoint=False)
angles = np.concatenate((angles, [angles[0]]))
```

在雷达图中用于将首尾数据点连接形成闭合多边形。

---

## 使用场景总结

| 图表类型 | NumPy 知识点 |
|---------|-------------|
| 折线图 | `linspace`, `sin`, `cos` |
| 柱状图 | `array`, `sum` |
| 散点图 | `random.randn`, `polyfit`, `poly1d` |
| 直方图 | `random.normal`, `mean`, `median` |
| 热力图 | `random.rand`, 对角线操作 |
| 箱线图 | `random.normal` 生成多组数据 |
| 雷达图 | `linspace`, `concatenate` 闭合多边形 |
| 面积图 | `sin`, `cos`, 数组运算 |

---

## 参考

- 详细 NumPy 教程：参见项目中的 `Numpy.md`
- 官方文档：https://numpy.org/doc/