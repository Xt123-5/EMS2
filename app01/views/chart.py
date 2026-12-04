# ============================================================
# 模块：数据统计（ECharts）
# 作用：后端只返回 {"status": True, "data": ...} 形式的 JSON，
#      前端拿到数据后填入 ECharts 的 option 再渲染。
#      数据与展示解耦，换图表类型只改前端。
# ============================================================
from django.shortcuts import render
from django.http import JsonResponse


# ============================================================
# 视图函数：数据统计页面
# URL: /chart/list/
# ============================================================
def chart_list(request):
    """ 数据统计页面 """
    return render(request, 'chart_list.html')


# ============================================================
# API接口：柱状图数据
# URL: /chart/bar/
# 返回：图例、横轴、数据系列
# ============================================================
def chart_bar(request):
    """ 构造柱状图的数据 """
    legend = ["梁吉宁", "武沛齐"]
    series_list = [
        {"name": '梁吉宁', "type": 'bar', "data": [15, 20, 36, 10, 10, 10]},
        {"name": '武沛齐', "type": 'bar', "data": [45, 10, 66, 40, 20, 50]}
    ]
    x_axis = ['1月', '2月', '4月', '5月', '6月', '7月']

    result = {
        "status": True,
        "data": {'legend': legend, 'series_list': series_list, 'x_axis': x_axis, }
    }
    return JsonResponse(result)


# ============================================================
# API接口：饼图数据
# URL: /chart/pie/
# 返回：[{value, name}, ...]
# ============================================================
def chart_pie(request):
    """ 构造饼图的数据 """
    db_data_list = [
        {"value": 2048, "name": 'IT部门'},
        {"value": 1735, "name": '运营'},
        {"value": 580, "name": '新媒体'},
    ]
    return JsonResponse({"status": True, "data": db_data_list})


# ============================================================
# API接口：折线图数据
# URL: /chart/line/
# 返回：图例、横轴、数据系列
# ============================================================
def chart_line(request):
    """ 构造折线图的数据 """
    legend = ["上海", "广西"]
    series_list = [
        {"name": '上海', "type": 'line', "stack": 'Total', "data": [15, 20, 36, 10, 10, 10]},
        {"name": '广西', "type": 'line', "stack": 'Total', "data": [45, 10, 66, 40, 20, 50]}
    ]
    x_axis = ['1月', '2月', '4月', '5月', '6月', '7月']

    result = {
        "status": True,
        "data": {'legend': legend, 'series_list': series_list, 'x_axis': x_axis, }
    }
    return JsonResponse(result)


# ============================================================
# 视图函数：highcharts 示例
# URL: /chart/highcharts/
# ============================================================
def highcharts(request):
    """ highcharts示例 """
    return render(request, 'highcharts.html')
