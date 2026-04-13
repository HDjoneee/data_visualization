"""
数据可视化项目
使用 NumPy 和 Matplotlib 创建各种图表
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

plt.rcParams["font.sans-serif"] = ["SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

output_dir = Path("charts")
output_dir.mkdir(exist_ok=True)


def basic_line_chart():
    """基础折线图"""
    x = np.linspace(0, 10, 100)
    y1 = np.sin(x)
    y2 = np.cos(x)

    plt.figure(figsize=(10, 6))
    plt.plot(x, y1, label="sin(x)", color="#2563eb", linewidth=2)
    plt.plot(x, y2, label="cos(x)", color="#8b5cf6", linewidth=2)
    plt.title("三角函数", fontsize=16, fontweight="bold")
    plt.xlabel("X 轴")
    plt.ylabel("Y 轴")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig(output_dir / "basic_line.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("✓ 基础折线图已保存")


def bar_chart():
    """柱状图"""
    categories = ["Python", "JavaScript", "Java", "C++", "Go"]
    values = np.array([45, 30, 25, 15, 20])

    plt.figure(figsize=(10, 6))
    colors = ["#2563eb", "#8b5cf6", "#10b981", "#f59e0b", "#ef4444"]
    bars = plt.bar(categories, values, color=colors, edgecolor="white", linewidth=2)

    for bar, val in zip(bars, values):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1,
            f"{val}%",
            ha="center",
            va="bottom",
            fontweight="bold",
        )

    plt.title("编程语言使用统计", fontsize=16, fontweight="bold")
    plt.ylabel("使用比例 (%)")
    plt.ylim(0, 55)
    plt.savefig(output_dir / "bar_chart.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("✓ 柱状图已保存")


def scatter_plot():
    """散点图"""
    np.random.seed(42)
    n = 100
    x = np.random.randn(n)
    y = x * 2 + np.random.randn(n) * 0.5

    plt.figure(figsize=(10, 6))
    plt.scatter(
        x, y, alpha=0.6, c=y, cmap="coolwarm", s=60, edgecolors="white", linewidth=0.5
    )

    z = np.polyfit(x, y, 1)
    p = np.poly1d(z)
    plt.plot(x, p(x), "r--", linewidth=2, label=f"拟合线: y={z[0]:.2f}x+{z[1]:.2f}")

    plt.colorbar(label="Y值")
    plt.title("相关性分析", fontsize=16, fontweight="bold")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig(output_dir / "scatter_plot.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("✓ 散点图已保存")


def pie_chart():
    """饼图"""
    sizes = np.array([35, 25, 20, 12, 8])
    labels = ["大学生", "上班族", "自由职业", "退休", "其他"]
    colors = ["#2563eb", "#8b5cf6", "#10b981", "#f59e0b", "#94a3b8"]
    explode = (0.05, 0, 0, 0, 0)

    plt.figure(figsize=(10, 8))
    wedges, texts, autotexts = plt.pie(
        sizes,
        explode=explode,
        labels=labels,
        colors=colors,
        autopct="%1.1f%%",
        shadow=True,
        startangle=90,
        textprops={"fontsize": 12},
    )
    for autotext in autotexts:
        autotext.set_color("white")
        autotext.set_fontweight("bold")

    plt.title("职业分布", fontsize=16, fontweight="bold")
    plt.savefig(output_dir / "pie_chart.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("✓ 饼图已保存")


def histogram():
    """直方图"""
    np.random.seed(42)
    data = np.random.normal(loc=170, scale=10, size=1000)

    plt.figure(figsize=(10, 6))
    n, bins, patches = plt.hist(
        data, bins=30, color="#2563eb", edgecolor="white", alpha=0.7
    )

    for i, patch in enumerate(patches):
        if bins[i] < 165 or bins[i] > 180:
            patch.set_facecolor("#ef4444")

    plt.axvline(
        data.mean(),
        color="red",
        linestyle="--",
        linewidth=2,
        label=f"平均值: {data.mean():.1f}",
    )
    plt.axvline(
        np.median(data),
        color="green",
        linestyle="--",
        linewidth=2,
        label=f"中位数: {np.median(data):.1f}",
    )

    plt.title("身高分布", fontsize=16, fontweight="bold")
    plt.xlabel("身高 (cm)")
    plt.ylabel("人数")
    plt.legend()
    plt.grid(True, alpha=0.3, axis="y")
    plt.savefig(output_dir / "histogram.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("✓ 直方图已保存")


def heatmap():
    """热力图"""
    matrix = np.random.rand(8, 8)
    matrix = (matrix + matrix.T) / 2
    np.fill_diagonal(matrix, 1)

    plt.figure(figsize=(10, 8))
    im = plt.imshow(matrix, cmap="YlOrRd", aspect="auto")
    plt.colorbar(im, label="相关性")

    labels = ["Python", "Java", "C++", "HTML", "CSS", "JS", "SQL", "Git"]
    plt.xticks(range(8), labels, rotation=45, ha="right")
    plt.yticks(range(8), labels)

    for i in range(8):
        for j in range(8):
            plt.text(
                j,
                i,
                f"{matrix[i, j]:.2f}",
                ha="center",
                va="center",
                color="white" if matrix[i, j] > 0.6 else "black",
                fontsize=9,
            )

    plt.title("技能相关性矩阵", fontsize=16, fontweight="bold")
    plt.tight_layout()
    plt.savefig(output_dir / "heatmap.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("✓ 热力图已保存")


def box_plot():
    """箱线图"""
    np.random.seed(42)
    data = [
        np.random.normal(60, 10, 100),
        np.random.normal(70, 8, 100),
        np.random.normal(75, 12, 100),
        np.random.normal(65, 15, 100),
    ]
    labels = ["A班", "B班", "C班", "D班"]

    plt.figure(figsize=(10, 6))
    bp = plt.boxplot(data, labels=labels, patch_artist=True)

    colors = ["#2563eb", "#8b5cf6", "#10b981", "#f59e0b"]
    for patch, color in zip(bp["boxes"], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)

    plt.title("各班成绩分布", fontsize=16, fontweight="bold")
    plt.ylabel("分数")
    plt.grid(True, alpha=0.3, axis="y")
    plt.savefig(output_dir / "box_plot.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("✓ 箱线图已保存")


def subplots_demo():
    """多子图组合"""
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))

    x = np.linspace(0, 10, 50)

    axes[0, 0].plot(x, np.sin(x), "#2563eb", linewidth=2)
    axes[0, 0].set_title("正弦波", fontsize=12, fontweight="bold")
    axes[0, 0].grid(True, alpha=0.3)

    axes[0, 1].bar(
        ["甲", "乙", "丙", "丁"],
        [85, 72, 90, 68],
        color=["#2563eb", "#8b5cf6", "#10b981", "#f59e0b"],
    )
    axes[0, 1].set_title("季度销售", fontsize=12, fontweight="bold")
    axes[0, 1].set_ylabel("万元")
    axes[0, 1].grid(True, alpha=0.3, axis="y")

    axes[1, 0].scatter(
        np.random.randn(50), np.random.randn(50), alpha=0.6, c="#8b5cf6", s=50
    )
    axes[1, 0].set_title("随机分布", fontsize=12, fontweight="bold")
    axes[1, 0].grid(True, alpha=0.3)

    sizes = [30, 25, 20, 15, 10]
    axes[1, 1].pie(
        sizes,
        labels=["北京", "上海", "广州", "深圳", "其他"],
        autopct="%1.1f%%",
        colors=["#ef4444", "#f59e0b", "#10b981", "#2563eb", "#8b5cf6"],
    )
    axes[1, 1].set_title("城市占比", fontsize=12, fontweight="bold")

    plt.suptitle("数据分析仪表板", fontsize=18, fontweight="bold", y=1.02)
    plt.tight_layout()
    plt.savefig(output_dir / "dashboard.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("✓ 组合仪表板已保存")


def radar_chart():
    """雷达图"""
    categories = ["编程", "数学", "英语", "沟通", "创意", "逻辑"]
    values = np.array([85, 72, 68, 90, 75, 88])
    values = np.concatenate((values, [values[0]]))
    angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False)
    angles = np.concatenate((angles, [angles[0]]))

    plt.figure(figsize=(8, 8))
    ax = plt.subplot(111, polar=True)
    ax.plot(angles, values, "o-", linewidth=2, color="#2563eb")
    ax.fill(angles, values, alpha=0.25, color="#2563eb")
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories, fontsize=11)
    ax.set_ylim(0, 100)
    ax.set_yticks([20, 40, 60, 80, 100])
    ax.set_yticklabels(["20", "40", "60", "80", "100"], fontsize=8)

    plt.title("个人能力评估", fontsize=16, fontweight="bold", pad=20)
    plt.savefig(output_dir / "radar_chart.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("✓ 雷达图已保存")


def area_chart():
    """面积图"""
    x = np.linspace(0, 10, 50)
    y1 = np.sin(x) * 20 + 50
    y2 = np.cos(x) * 15 + 45

    plt.figure(figsize=(10, 6))
    plt.fill_between(x, 0, y1, alpha=0.4, color="#2563eb", label="产品A")
    plt.fill_between(x, 0, y2, alpha=0.4, color="#8b5cf6", label="产品B")
    plt.plot(x, y1, color="#2563eb", linewidth=2)
    plt.plot(x, y2, color="#8b5cf6", linewidth=2)

    plt.title("产品销量趋势", fontsize=16, fontweight="bold")
    plt.xlabel("月份")
    plt.ylabel("销量")
    plt.legend(loc="upper right")
    plt.grid(True, alpha=0.3)
    plt.savefig(output_dir / "area_chart.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("✓ 面积图已保存")


if __name__ == "__main__":
    print("=" * 50)
    print("开始生成数据可视化图表...")
    print("=" * 50)

    basic_line_chart()
    bar_chart()
    scatter_plot()
    pie_chart()
    histogram()
    heatmap()
    box_plot()
    subplots_demo()
    radar_chart()
    area_chart()

    print("=" * 50)
    print(f"所有图表已保存到 {output_dir.absolute()}")
    print("=" * 50)
