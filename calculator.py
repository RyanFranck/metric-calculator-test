class MetricCalculator:
    def __init__(self):
        self.results = []

    def calculate_mean(self, data):
        """
        计算数据的平均值

        Args:
            data: 数字列表或元组

        Returns:
            float: 平均值

        Raises:
            TypeError: 如果输入不是可迭代对象
            ValueError: 如果数据为空或包含非数字元素
        """
        # 输入验证
        if not hasattr(data, '__iter__'):
            raise TypeError("输入数据必须是可迭代对象（列表、元组等）")

        if len(data) == 0:
            raise ValueError("数据不能为空")

        # 验证所有元素都是数字
        for item in data:
            if not isinstance(item, (int, float)):
                raise ValueError(f"数据包含非数字元素: {item}")

        return sum(data) / len(data)

    def calculate_accuracy(self, y_true, y_pred):
        """
        计算预测准确率

        Args:
            y_true: 真实标签列表
            y_pred: 预测标签列表

        Returns:
            float: 准确率（0-1之间）

        Raises:
            TypeError: 如果输入不是可迭代对象
            ValueError: 如果输入长度不匹配或为空
        """
        # 输入验证
        if not hasattr(y_true, '__iter__') or not hasattr(y_pred, '__iter__'):
            raise TypeError("输入必须是可迭代对象")

        if len(y_true) == 0 or len(y_pred) == 0:
            raise ValueError("输入数据不能为空")

        if len(y_true) != len(y_pred):
            raise ValueError(f"真实标签和预测标签长度不匹配: {len(y_true)} != {len(y_pred)}")

        # 计算准确率
        correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
        return correct / len(y_true)

    def add_metric(self, name, value):
        """
        添加指标结果

        Args:
            name: 指标名称
            value: 指标值

        Raises:
            TypeError: 如果名称不是字符串或值不是数字
        """
        if not isinstance(name, str):
            raise TypeError("指标名称必须是字符串")

        if not isinstance(value, (int, float)):
            raise TypeError("指标值必须是数字")

        self.results.append((name, value))

    def get_results(self):
        """
        获取所有指标结果

        Returns:
            list: 包含(名称, 值)元组的列表
        """
        return self.results.copy()  # 返回副本避免外部修改

    def clear_results(self):
        """
        清空所有指标结果
        """
        self.results.clear()

    def calculate_and_add_mean(self, data, metric_name="mean"):
        """
        计算平均值并添加到结果中

        Args:
            data: 输入数据
            metric_name: 指标名称（默认为"mean"）

        Returns:
            float: 计算的平均值
        """
        mean_value = self.calculate_mean(data)
        self.add_metric(metric_name, mean_value)
        return mean_value

    def calculate_and_add_accuracy(self, y_true, y_pred, metric_name="accuracy"):
        """
        计算准确率并添加到结果中

        Args:
            y_true: 真实标签
            y_pred: 预测标签
            metric_name: 指标名称（默认为"accuracy"）

        Returns:
            float: 计算的准确率
        """
        accuracy_value = self.calculate_accuracy(y_true, y_pred)
        self.add_metric(metric_name, accuracy_value)
        return accuracy_value

    def get_metric(self, name):
        """
        根据名称获取特定指标值

        Args:
            name: 指标名称

        Returns:
            float: 指标值，如果不存在则返回None

        Raises:
            TypeError: 如果名称不是字符串
        """
        if not isinstance(name, str):
            raise TypeError("指标名称必须是字符串")

        for metric_name, value in self.results:
            if metric_name == name:
                return value
        return None

    def __str__(self):
        """返回格式化的结果字符串"""
        if not self.results:
            return "No metrics calculated yet."

        result_str = "Metric Results:\n"
        for name, value in self.results:
            result_str += f"{name}: {value:.4f}\n" if isinstance(value, float) else f"{name}: {value}\n"
        return result_str
