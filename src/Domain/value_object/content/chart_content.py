from content.content import Content
from typing import List

class ChartContent(Content):
    chart_type: str
    chart_title: str
    chart_x_axis: str
    chart_y_axis: str
    legend: str
    chart_data: List[List[str]]
