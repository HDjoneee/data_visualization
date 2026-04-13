# NumPy 库详细指南

> 版本: 2.x | 官方文档: https://numpy.org/doc/

---

## 目录

1. [基础概念](#一基础概念)
2. [数组创建](#二数组创建)
3. [数组属性](#三数组属性)
4. [数据类型](#四数据类型)
5. [索引与切片](#五索引与切片)
6. [数组形状操作](#六数组形状操作)
7. [数学运算](#七数学运算)
8. [排序与搜索](#八排序与搜索)
9. [集合运算](#九集合运算)
10. [线性代数](#十线性代数)
11. [随机数生成](#十一随机数生成)
12. [文件IO](#十二文件io)
13. [广播机制](#十三广播机制)
14. [高级功能](#十四高级功能)
15. [实用技巧](#十五实用技巧)

---

## 一、基础概念

NumPy 是 Python 科学计算的基础库，核心是 n 维数组对象 (ndarray)。

```python
import numpy as np

# 创建数组
a = np.array([1, 2, 3, 4, 5])
b = np.array([[1, 2, 3], [4, 5, 6]])
c = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])  # 3维数组
```

---

## 二、数组创建

| 函数 | 说明 |
|------|------|
| `np.array()` | 从列表创建 |
| `np.zeros()` | 全零数组 |
| `np.ones()` | 全一数组 |
| `np.empty()` | 未初始化数组 |
| `np.arange()` | 范围数组 |
| `np.linspace()` | 等差序列 |
| `np.logspace()` | 等比序列 |
| `np.random.rand()` | 随机浮点数 [0,1) |
| `np.random.randint()` | 随机整数 |
| `np.eye()` | 单位矩阵 |
| `np.identity()` | 对角矩阵 |

```python
np.zeros((3, 4))          # 3x4 全零矩阵
np.ones((2, 3), dtype=int)  # 整数类型全一矩阵
np.arange(0, 10, 2)       # [0, 2, 4, 6, 8]
np.linspace(0, 1, 5)      # [0., 0.25, 0.5, 0.75, 1.]
np.logspace(0, 2, 5)      # [1., 10., 100., 1000., 10000.]
np.random.rand(3, 2)      # 3x2 随机数组
np.random.randint(0, 10, (3, 4))  # 0-9 随机整数
np.eye(3)                 # 3x3 单位矩阵
np.identity(4)            # 4x4 对角矩阵
np.diag([1, 2, 3])        # 对角矩阵
np.full((2, 3), 7)        # 填充指定值
```

### 从现有数组创建

```python
np.asarray(a)             # 转换，不复制（避免修改原数组）
np.fromiter(iter, dtype)  # 从迭代器创建
np.fromfunction(lambda i, j: i + j, (3, 3))  # 函数生成
```

---

## 三、数组属性

```python
a = np.array([[1, 2, 3], [4, 5, 6]])

a.ndim      # 维度数 (2)
a.shape     # 形状 (2, 3)
a.size      # 元素总数 (6)
a.dtype     # 数据类型 (int64)
a.itemsize  # 每个元素字节数 (8)
a.data      # 实际数据缓冲区
a.strides   # 连续元素间的字节偏移
a.flags     # 内存布局标志
a.nbytes    # 总字节数
```

---

## 四、数据类型

| 类型码 | 说明 |
|--------|------|
| `np.int8/16/32/64` | 有符号整数 (8/16/32/64位) |
| `np.uint8/16/32/64` | 无符号整数 |
| `np.float16/32/64` | 半/单/双精度浮点 |
| `np.complex64/128` | 复数 (实部+虚部) |
| `np.bool` | 布尔值 |
| `np.object` | Python对象 |
| `np.str` | Unicode字符串 |
| `np.datetime64` | 日期时间 |
| `np.timedelta64` | 时间差 |

```python
# 创建时指定类型
a = np.array([1, 2, 3], dtype=np.float32)

# 转换数据类型
a = np.array([1.5, 2.7, 3.8])
a.astype(int)             # 转整数 [1, 2, 3]
a.astype(np.uint8)        # 转无符号字节

# 重新解释类型
a = np.array([256, 257, 258], dtype=np.uint8)  # uint8 溢出
a.view(np.int8)           # 按int8解释
```

---

## 五、索引与切片

### 基本索引

```python
a = np.arange(12).reshape(3, 4)

a[1, 2]              # 第2行第3列
a[-1, -1]            # 最后一行最后一列
a[1]                 # 第2行（返回1维数组）
a[1, :]              # 第2行
a[:, 2]              # 第3列
```

### 切片

```python
a[0:2, 1:3]         # 前2行，2-3列 (2x2)
a[::2, ::2]         # 隔行隔列取
a[::-1, ::-1]       # 翻转
a[:, np.newaxis]    # 添加维度
a[0, 1:4:2]         # 步长为2
```

### 布尔索引

```python
a = np.arange(12).reshape(3, 4)

mask = a > 6
a[mask]              # [7, 8, 9, 10, 11]
a[a % 2 == 0]        # 偶数元素

# 多条件
a[(a > 3) & (a < 10)] = 0
```

### 花式索引

```python
a = np.arange(20).reshape(4, 5)

# 取指定位置
rows = [0, 2, 3]
cols = [1, 3, 4]
a[rows, cols]                 # (0,1), (2,3), (3,4)

# np.ix_ 构建网格索引
a[np.ix_([0, 2], [1, 3])]     # 取子矩阵

# 布尔数组索引
mask = a > 10
a[mask]                       # 展平后符合条件的值

# np.take 按索引取
indices = [0, 2, 4]
np.take(a, indices, axis=0)  # 按第一轴取行
```

### 条件赋值

```python
np.where(a > 5, a, 0)        # 条件赋值
np.select([a < 3, a < 5], [a, a**2], default=0)  # 多条件
np.piecewise(a, [a < 0, a > 0], [-1, 1, 0])       # 分段函数
```

---

## 六、数组形状操作

### 重塑与展平

```python
a = np.arange(12)

a.reshape(3, 4)       # 改变形状 (3, 4)
a.flatten()          # 展平为一维（副本）
a.ravel()            # 展平为一维（视图，可能节省内存）
a.reshape(-1, 4)     # 自动推断维度
```

### 转置与轴交换

```python
a = np.arange(12).reshape(3, 4)

a.T                   # 转置
a.swapaxes(0, 1)     # 交换轴
np.moveaxis(a, 0, 2) # 移动轴到新位置
np.transpose(a, (1, 0))  # 自定义轴顺序
```

### 维度操作

```python
# 添加维度
a = np.arange(3)     # (3,)
a[np.newaxis, :]     # (1, 3)
a[:, np.newaxis]     # (3, 1)
np.expand_dims(a, axis=0)  # 同上

# 移除单维度
a = np.arange(3).reshape(1, 3, 1)
a.squeeze()          # (3,)
np.squeeze(a, axis=1)  # 移除指定单维度
```

### 拼接与分割

```python
a = np.arange(6).reshape(2, 3)
b = np.arange(6).reshape(2, 3) + 10

# 拼接
np.concatenate([a, b], axis=0)   # 垂直拼接 (4, 3)
np.concatenate([a, b], axis=1)   # 水平拼接 (2, 6)
np.vstack([a, b])                # 垂直拼接
np.hstack([a, b])                # 水平拼接
np.dstack([a, b])                # 深度拼接
np.block([[a, b]])               # 块拼接

# 分割
c = np.arange(12).reshape(3, 4)
np.split(c, 3, axis=0)          # 分成3份（行）
np.split(c, [1, 3], axis=0)    # 按索引分割
np.hsplit(c, 2)                 # 水平分割（列）
np.vsplit(c, 3)                 # 垂直分割（行）
np.array_split(c, 4, axis=0)   # 不等分割
```

### 重复与平铺

```python
a = np.array([1, 2, 3])

np.repeat(a, 3)        # 重复每个元素 [1,1,1,2,2,2,3,3,3]
np.tile(a, 2)          # 平铺整个数组 [1,2,3,1,2,3]
np.tile(a, (2, 3))     # 2行3列平铺
```

---

## 七、数学运算

### 算术运算

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

a + b         # [5, 7, 9]  加法
a - b         # [-3, -3, -3]  减法
a * b         # [4, 10, 18]  逐元素乘法
a / b         # [0.25, 0.4, 0.5]  除法
a // b        # [0, 0, 0]  整除
a ** b        # [1, 32, 729]  幂运算
a % b         # [1, 2, 3]  取模

# 矩阵乘法
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
A @ B                      # 矩阵乘法
np.dot(A, B)               # 同上
A.dot(B)                   # 同上

# 逐元素数学函数
np.add(a, b)               # +
np.subtract(a, b)          # -
np.multiply(a, b)          # *
np.divide(a, b)            # /
np.power(a, 2)             # 幂
np.mod(a, b)               # %
np.floor_divide(a, b)      # //
np.remainder(a, b)         # %
```

### 比较运算

```python
a = np.array([1, 2, 3])
b = np.array([2, 2, 2])

a == b         # [False, True, False]
a != b         # [True, False, True]
a > b          # [False, False, True]
a >= b         # [False, True, True]
a < b          # [True, False, False]
a <= b         # [True, True, False]

np.array_equal(a, b)       # False
np.array_equiv(a, b)       # False
np.allclose(a, b, rtol=1e-5)  # 容差比较
```

### 统计运算

```python
a = np.arange(12).reshape(3, 4)

np.sum(a)              # 66  总和
np.prod(a)             # 0  乘积（包含0）
np.mean(a)             # 5.5  均值
np.std(a)              # 3.452  标准差
np.var(a)              # 11.9167  方差
np.min(a)              # 0  最小值
np.max(a)              # 11  最大值
np.argmin(a)           # 0  最小值索引
np.argmax(a)           # 11  最大值索引
np.median(a)           # 5.5  中位数
np.percentile(a, 25)   # 2.75  分位数
np.nanquantile(a, 0.5)  # 忽略NaN的分位数

# 沿轴运算
np.sum(a, axis=0)      # [12, 15, 18, 21]  按列求和
np.sum(a, axis=1)      # [6, 22, 38]  按行求和
np.mean(a, axis=0)     # [4., 5., 6., 7.]  按列求均值

# 累计运算
np.cumsum(a)           # 累计和
np.cumprod(a)          # 累计积
np.diff(a)             # 相邻差分
```

### 三角函数

```python
np.sin(a)              # 正弦
np.cos(a)              # 余弦
np.tan(a)              # 正切
np.arcsin(a)           # 反正弦
np.arccos(a)           # 反余弦
np.arctan(a)           # 反正切
np.degrees(a)          # 弧度转角度
np.radians(a)          # 角度转弧度
np.hypot(3, 4)         # 勾股定理 sqrt(3²+4²) = 5
```

### 指数与对数

```python
np.exp(a)              # e^a
np.expm1(a)            # e^a - 1 (更精确的小数运算)
np.log(a)              # ln(a)
np.log1p(a)            # ln(1+a) (更精确的小数运算)
np.log2(a)             # log2(a)
np.log10(a)            # log10(a)
np.logaddexp(a, b)     # log(e^a + e^b)
```

### 其他数学函数

```python
np.sqrt(a)             # 平方根
np.cbrt(a)             # 立方根
np.abs(a)              # 绝对值
np.sign(a)             # 符号函数 (-1, 0, 1)
np.reciprocal(a)      # 倒数 1/a

np.round(a, 2)         # 四舍五入
np.floor(a)            # 向下取整
np.ceil(a)             # 向上取整
np.trunc(a)            # 截断小数
np.rint(a)             # 四舍五入到最近的整数

np.clip(a, 0, 10)      # 限制范围 [0, 10]
np.maximum(a, b)       # 逐元素取大
np.minimum(a, b)       # 逐元素取小
np.fmax(a, b)          # 忽略NaN
np.fmin(a, b)          # 忽略NaN
```

### 布尔运算

```python
a = np.array([True, False, True])

np.any(a)              # True  是否有任意True
np.all(a)              # False  是否全部True
np.logical_and(a, b)   # 逐元素与
np.logical_or(a, b)    # 逐元素或
np.logical_not(a)      # 逐元素非
np.logical_xor(a, b)   # 逐元素异或

# 掩膜数组
mask = np.array([True, False, True])
np.ma.array(a, mask=mask)  # 创建掩膜数组
```

---

## 八、排序与搜索

```python
a = np.array([3, 1, 4, 1, 5, 9, 2, 6])

np.sort(a)               # 排序（副本）
a.sort()                 # 原地排序
np.argsort(a)            # 返回排序索引
np.lexsort(keys)         # 多关键字排序

np.nonzero(a)            # 非零元素索引
np.where(a > 3)          # 条件索引
np.searchsorted(a, 4)    # 二分搜索插入位置
np.extract(a > 3, a)     # 提取满足条件的元素

# 部分排序
np.partition(a, 3)       # 前3小的元素（无序）
np.argpartition(a, 3)    # 前3小的索引

# 沿轴排序
b = np.array([[3, 1, 4], [1, 5, 9]])
np.sort(b, axis=1)       # 按行排序
np.sort(b, axis=0)       # 按列排序
```

---

## 九、集合运算

```python
a = np.array([1, 2, 2, 3, 4])
b = np.array([3, 4, 4, 5])

np.unique(a)               # 去重 [1, 2, 3, 4]
np.unique(a, return_counts=True)  # 去重并计数
np.unique(a, return_index=True)   # 去重并返回首次出现索引

np.union1d(a, b)          # 并集 [1, 2, 3, 4, 5]
np.intersect1d(a, b)      # 交集 [3, 4]
np.setdiff1d(a, b)        # 差集 a中有b中没有 [1, 2]
np.setxor1d(a, b)         # 对称差集 [1, 2, 5]
np.in1d(a, b)             # a元素是否在b中 [False, False, False, True, True]

# 判断集合关系
np.array_equal(np.unique(a), np.unique(b))  # 去重后是否相等
```

---

## 十、线性代数

### 基础运算

```python
A = np.array([[4, 2, 0], [9, 3, 5], [2, 6, 7]])
B = np.array([[1, 0, 2], [0, 1, 0], [2, 0, 1]])

np.linalg.inv(A)          # 逆矩阵
np.linalg.det(A)          # 行列式
np.linalg.matrix_rank(A)  # 矩阵秩
np.linalg.trace(A)        # 迹（对角线和）
np.linalg.slogdet(A)      # 行列式（对数形式，防溢出）
```

### 矩阵分解

```python
# LU分解
from scipy.linalg import lu
P, L, U = lu(A)           # A = PLU

# QR分解
Q, R = np.linalg.qr(A)    # A = QR

# SVD奇异值分解
U, S, Vt = np.linalg.svd(A)  # A = USVt
np.linalg.svd(A, compute_uv=False)  # 只返回奇异值

# Cholesky分解（正定矩阵）
L = np.linalg.cholesky(A @ A.T)

# 特征值与特征向量
eigenvalues, eigenvectors = np.linalg.eig(A)
# 对称矩阵的特征值（更快）
eigenvalues, eigenvectors = np.linalg.eigh(A)
```

### 方程组求解

```python
# 解 Ax = b
A = np.array([[2, 1], [1, 3]])
b = np.array([3, 4])

x = np.linalg.solve(A, b)           # 解线性方程组
x = np.linalg.lstsq(A, b, rcond=None)[0]  # 最小二乘解

# 解 Ay = b（Y是矩阵）
Y = np.array([[1, 2], [3, 4]])
X = np.linalg.solve(A, Y)
```

### 范数

```python
a = np.array([3, 4])

np.linalg.norm(a)                    # 2-范数（Frobenius）= 5
np.linalg.norm(a, ord=1)             # 1-范数 = 7
np.linalg.norm(a, ord=2)             # 2-范数 = 5
np.linalg.norm(a, ord=np.inf)       # 无穷范数 = 4

# 矩阵范数
np.linalg.norm(A, ord='fro')         # Frobenius范数
np.linalg.norm(A, ord=np.inf)        # 无穷范数（行和）
np.linalg.norm(A, ord=1)             # 1-范数（列和）
```

### 条件数

```python
np.linalg.cond(A)                   # 条件数（最大/最小奇异值）
np.linalg.cond(A, p=2)               # 2-范数条件数
np.linalg.matrix_rank(A)            # 矩阵秩
```

### 稀疏矩阵（需 scipy）

```python
from scipy import sparse

# 创建稀疏矩阵
A = sparse.csr_matrix([[0, 1, 0], [1, 0, 1], [0, 1, 0]])

# 格式转换
A.tocsr()                           # Compressed Sparse Row
A.tocsc()                           # Compressed Sparse Column
A.tocoo()                           # Coordinate Format
A.todense()                         # 转为密集矩阵
A.toarray()                         # 同上

# 稀疏矩阵运算
B = sparse.csr_matrix([[1, 0, 2], [0, 1, 0], [2, 0, 1]])
C = A @ B                           # 矩阵乘法
D = A + B                           # 矩阵加法

# 从密集创建
S = sparse.csr_matrix(dense_matrix)
S = sparse.lil_matrix(dense_matrix)
```

---

## 十一、随机数生成

### 基本随机数

```python
np.random.seed(42)                  # 设置种子（可复现）
np.random.rand(3, 4)               # [0,1) 均匀分布 (3x4)
np.random.randn(3, 4)               # 标准正态分布 (3x4)
np.random.randint(0, 10, (3, 4))    # 整数随机数 [0, 10)
np.random.random((3, 4))            # [0,1) 同rand()
np.random.uniform(0, 1, (3, 4))     # 均匀分布
```

### 离散分布

```python
# 二项分布：n次试验中成功次数
np.random.binomial(10, 0.5, 100)    # 10次试验，成功概率0.5

# 泊松分布：单位时间内事件发生次数
np.random.poisson(5, 100)          # lambda=5

# 几何分布：首次成功所需的试验次数
np.random.geometric(0.3, 100)       # 成功概率0.3

# 负二项分布：r次成功所需的试验次数
np.random.negative_binomial(5, 0.5, 100)

# 超几何分布
np.random.hypergeometric(10, 5, 5, 100)
```

### 连续分布

```python
# 正态（高斯）分布
np.random.normal(0, 1, (3, 4))      # 均值0，标准差1

# 均匀分布
np.random.uniform(0, 1, (3, 4))

# 指数分布
np.random.exponential(1, (3, 4))   # scale=1

# Gamma分布
np.random.gamma(2, 2, (3, 4))      # shape=2, scale=2

# Beta分布
np.random.beta(0.5, 0.5, (3, 4))

# 卡方分布
np.random.chisquare(3, (3, 4))     # df=3

# F分布
np.random.f(2, 5, (3, 4))          # df1=2, df2=5

# 拉普拉斯分布
np.random.laplace(0, 1, (3, 4))

# Logistic分布
np.random.logistic(0, 1, (3, 4))
```

### 多元分布

```python
# 多元正态分布
mean = [0, 0]
cov = [[1, 0], [0, 1]]
np.random.multivariate_normal(mean, cov, (3, 4))

# 多元t分布
np.random.multivariate_t(mean, cov, 10)

# Dirichlet分布
np.random.dirichlet([1, 2, 3], 10)
```

### 随机数组操作

```python
a = np.arange(10)

np.random.shuffle(a)                           # 原地洗牌
indices = np.random.permutation(10)             # 返回新排列
a[indices]                                      # 按随机索引取值

# 随机采样
np.random.choice(a, size=5, replace=False)      # 无放回抽样
np.random.choice(a, size=5, replace=True)       # 有放回抽样
np.random.choice(['a', 'b', 'c'], size=(3, 4), p=[0.5, 0.3, 0.2])  # 指定概率
```

---

## 十二、文件IO

### 二进制格式

```python
# 保存单个数组
a = np.arange(10)
np.save('a.npy', a)

# 保存多个数组
b = np.arange(10, 20)
np.savez('ab.npz', a=a, b=b)

# 加载
a = np.load('a.npy')
data = np.load('ab.npz')
data['a']                                      # 取a
data['b']                                      # 取b

# 压缩格式
np.savez_compressed('ab_compressed.npz', a=a, b=b)
```

### 文本格式

```python
# 保存
a = np.array([1, 2, 3, 4, 5])
np.savetxt('a.txt', a)
np.savetxt('a.csv', a, delimiter=',', fmt='%d')

# 加载
a = np.loadtxt('a.txt')
a = np.loadtxt('a.csv', delimiter=',')
a = np.genfromtxt('a.csv', delimiter=',')

# 更快的加载（跳过标题）
np.loadtxt('data.csv', skiprows=1)
```

### 内存映射

```python
# 创建内存映射文件（处理大数组）
mmap = np.memmap('large.bin', dtype='float32', mode='r', shape=(10000, 10000))

# 创建新文件
mmap = np.memmap('new.bin', dtype='float32', mode='w+', shape=(1000, 1000))
mmap[:] = np.random.rand(1000, 1000)
mmap.flush()                                    # 写入磁盘
```

---

## 十三、广播机制

### 广播规则

NumPy 自动将形状不兼容的数组扩展到兼容形状：
1. 从后往前比较维度
2. 维度相等，或其中一个为1，则兼容

```python
# 案例1: 标量与数组
a = np.array([1, 2, 3])
b = 5
a + b                           # [6, 7, 8]  广播成功

# 案例2: 一维与二维
a = np.arange(3).reshape(1, 3) # (1, 3)
b = np.arange(4).reshape(4, 1) # (4, 1)
a + b                           # (4, 3)  广播成功

# 案例3: 添加维度
a = np.arange(6).reshape(2, 3) # (2, 3)
b = np.arange(3)               # (3,)
a + b[np.newaxis, :]           # (2, 3)
a + b                          # (2, 3)  自动广播

# 案例4: 不兼容形状
# a = np.arange(3)  # (3,)
# b = np.arange(4)  # (4,)  不能广播!
```

---

## 十四、高级功能

### 结构化数组

```python
# 定义结构
dt = np.dtype([('name', 'U10'), ('age', 'i4'), ('weight', 'f4')])

# 创建数组
people = np.array([('Alice', 25, 55.5), ('Bob', 30, 72.3)], dtype=dt)

# 访问字段
people['name']                # ['Alice' 'Bob']
people['age']                 # [25 30]
people[0]['name']             # 'Alice'

# 嵌套结构
dt = np.dtype([('person', [('name', 'U10'), ('age', 'i4')]), ('score', 'f4')])
```

### 内存视图与副本

```python
a = np.arange(10)

# 视图（共享数据）
v = a.view()
v.base is a                  # True
v.flags.owndata              # False

# 副本（独立数据）
c = a.copy()
c.base is a                  # False

# 切片创建视图
s = a[2:5]                   # 视图
s = a[2:5].copy()            # 副本
```

### 矢量化函数

```python
@np.vectorize
def my_func(x):
    if x > 0:
        return x ** 2
    return 0

a = np.array([-2, -1, 0, 1, 2])
my_func(a)                   # [0, 0, 0, 1, 4]
```

### 记录数组

```python
# 类似于结构化数组但字段可作为属性访问
rec = np.rec.array([(1, 2.0), (3, 4.0)], dtype=[('x', 'i4'), ('y', 'f4')])
rec.x                        # [1, 3]
rec.y                        # [2.0, 4.0]
```

### 位运算

```python
a = np.array([5, 10, 15])

np.bitwise_and(a, 7)         # 按位与
np.bitwise_or(a, 8)          # 按位或
np.bitwise_xor(a, 5)         # 按位异或
np.invert(a)                 # 按位取反
np.left_shift(a, 1)          # 左移
np.right_shift(a, 1)         # 右移
```

### 日期时间数组

```python
# 创建日期数组
dates = np.datetime64('2024-01-01') + np.arange(10)
dates = np.arange('2024-01', '2024-02', dtype='datetime64[D]')

# 日期运算
delta = np.datetime64('2024-01-15') - np.datetime64('2024-01-01')  # 14天

# 工作日运算
np.busday_offset('2024-01-01', 5)   # 5个工作日后
np.is_busday(['2024-01-01', '2024-01-06'])  # [True, False]

# 格式化
np.datetime_as_string(dates, unit='D')
```

### 字符串操作

```python
a = np.array(['hello', 'world', 'numpy'])

np.char.upper(a)             # 大写
np.char.lower(a)             # 小写
np.char.title(a)             # 首字母大写
np.char.find(a, 'o')         # 查找子串位置（返回-1或索引）
np.char.replace(a, 'o', 'X') # 替换
np.char.join('-', a)         # 分割符连接
np.char.split(a, 'l')        # 分割
np.char.add(a, '!')           # 字符串拼接
np.char.strip(a)             # 去除空白
np.char.center(a, 10, '-')   # 居中填充
```

---

## 十五、实用技巧

### 数组比较与容差

```python
a = np.array([0.1] * 10)
np.sum(a) == 1               # False（浮点精度问题）
np.isclose(np.sum(a), 1)     # True（容差比较）
np.allclose(a, [1], rtol=1e-9, atol=1e-12)  # 相对/绝对容差

# 近似相等
np.isclose(1.0, 1.00001, rtol=1e-5)  # True
```

### 网格生成

```python
# 2D网格
x = np.linspace(0, 10, 11)
y = np.linspace(0, 5, 6)
X, Y = np.meshgrid(x, y)
Z = X ** 2 + Y ** 2

# 更高效的网格（复数步长表示点数）
X, Y = np.mgrid[0:10:11j, 0:5:6j]

# 极坐标网格
r = np.linspace(0, 1, 10)
theta = np.linspace(0, 2*np.pi, 20)
R, THETA = np.meshgrid(r, theta)
X = R * np.cos(THETA)
Y = R * np.sin(THETA)
```

### 傅里叶变换

```python
# 离散傅里叶变换
a = np.array([1, 2, 3, 4])
fft = np.fft.fft(a)                 # DFT
ifft = np.fft.ifft(fft)             # 逆DFT

# 实数FFT（更高效，只需一半数据）
rfft = np.fft.rfft(a)               # 只计算非冗余部分
irfft = np.fft.irfft(rfft)          # 逆变换

# 频率轴
freq = np.fft.fftfreq(10, d=0.1)    # 频率
rfreq = np.fft.rfftfreq(10, d=0.1)  # 实数FFT频率

# 2D FFT
img_fft = np.fft.fft2(img)          # 2D DFT
img_shift = np.fft.fftshift(img_fft)  # 移动零频率到中心
np.fft.ifftshift(img_shift)         # 逆移动

# 快速卷积
np.fft.convolve(signal, kernel, mode='valid')
```

### 窗口函数

```python
N = 50
np.hanning(N)    # 汉宁窗
np.hamming(N)    # 汉明窗
np.blackman(N)   # 布莱克曼窗
np.kaiser(N, beta=8)  # 凯泽窗
np.bartlett(N)   # 巴特利特窗

# 应用
windowed = signal * np.hanning(len(signal))
```

### 多项式运算

```python
# poly1d（旧API）
p = np.poly1d([1, -2, 1])   # x^2 - 2x + 1
p(3)                        # 求值 = 4
p.deriv()                   # 求导 = 2x - 2
p.integ()                   # 积分 = 1/3x^3 - x^2 + x

# 多项式函数
roots = np.roots([1, -3, 2])      # 求根 [2, 1]
coeffs = np.poly([1, 2])           # 从根创建多项式 [1, -3, 2]
np.polyval([1, -3, 2], 2)         # 代值计算 = 0
np.polyfit(x, y, 2)               # 多项式拟合

# polynomial包（新API，推荐）
from numpy.polynomial import polynomial as P
c = [1, -2, 1]                     # 1 - 2x + x^2
P.polyval(3, c)                    # 求值
P.polyder(c)                       # 求导
P.polyint(c)                       # 积分
P.polyadd(c, c)                    # 加法
P.polymul(c, c)                    # 乘法
P.polydiv(c, [1, -1])              # 除法

# Chebyshev多项式
from numpy.polynomial import chebyshev as T
T.chebval(0.5, [1, 0, 0])          # T_1(0.5) = 0.5
```

### 性能优化技巧

```python
# out参数避免分配新内存
result = np.zeros(1000)
np.sin(a, out=result)

# where参数控制赋值位置
np.where(a > 0, np.sqrt(a), 0)     # 正数开方，负数置0

# 避免复制
np.asarray(a)                      # 整数列不变，列表转数组
np.array(a)                        # 总是复制

# 内存布局
a = np.array([[1, 2, 3], [4, 5, 6]])
a.flags['C_CONTIGUOUS']            # True（C顺序）
a.flags['F_CONTIGUOUS']            # False（Fortran顺序）
a.T.copy('C')                      # 转为C连续

# 内存映射大文件
mmap = np.memmap('large.bin', dtype='float32', mode='r', shape=(10000, 10000))
```

### 图像处理基础

```python
# 模拟图像数组
img = np.random.randint(0, 256, (100, 100), dtype=np.uint8)

# 基本变换
np.fliplr(img)                     # 左右翻转
np.flipud(img)                     # 上下翻转
np.rot90(img)                      # 旋转90度
np.roll(img, 10, axis=1)           # 滚动

# 颜色通道
red = img[:, :, 0]
green = img[:, :, 1]
blue = img[:, :, 2]

# 直方图
hist, bins = np.histogram(img.flatten(), bins=256, range=[0, 256])

# 掩膜操作
mask = img > 128
img[mask] = 255
```

### 计算技巧

```python
# 欧氏距离
dist = np.linalg.norm(a - b)

# 移动平均
np.convolve(a, np.ones(5)/5, mode='valid')

# 相关性
np.corrcoef(a, b)                   # 相关系数矩阵
np.correlate(a, b)                  # 互相关

# 梯度
np.gradient(img)                    # 图像梯度
np.diff(a)                          # 差分

# 插值
from scipy import interpolate
f = interpolate.interp1d(x, y, kind='cubic')
y_new = f(x_new)
```

---

## 附录：常用速查表

### 创建数组

```python
np.arange(10)               # [0 1 2 3 4 5 6 7 8 9]
np.linspace(0, 1, 5)        # [0.   0.25 0.5  0.75 1.  ]
np.zeros(5)                 # [0. 0. 0. 0. 0.]
np.ones(5)                  # [1. 1. 1. 1. 1.]
np.eye(3)                   # 单位矩阵
np.random.rand(3, 4)        # 随机浮点数组
np.random.randint(0, 10, (3, 4))  # 随机整数数组
```

### 数组信息

```python
a.shape                    # 形状
a.ndim                     # 维度数
a.dtype                    # 数据类型
a.size                     # 元素总数
a.nbytes                   # 总字节数
```

### 数学统计

```python
np.sum(a)                  # 总和
np.mean(a)                 # 均值
np.std(a)                  # 标准差
np.min(a)                  # 最小值
np.max(a)                  # 最大值
np.argmin(a)               # 最小值索引
np.argmax(a)              # 最大值索引
```

### 线性代数

```python
A @ B                      # 矩阵乘法
A.T                        # 转置
np.linalg.inv(A)           # 逆矩阵
np.linalg.eig(A)           # 特征值分解
np.linalg.svd(A)          # SVD分解
np.linalg.solve(A, b)     # 解方程组
```

---

> 📚 更多内容请参考 [NumPy 官方文档](https://numpy.org/doc/)
