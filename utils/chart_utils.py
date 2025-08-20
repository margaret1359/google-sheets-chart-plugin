from pyecharts import options as opts
from pyecharts.charts import Bar, Line
import pandas as pd
from io import StringIO

def generate_bar_chart(title: str, data_csv: str) -> str:
    """
    Generates a bar chart from CSV data and returns its HTML code.
    Assumes the first column is labels, and subsequent columns are data series.
    """
    try:
        df = pd.read_csv(StringIO(data_csv))
        
        labels = df.iloc[:, 0].tolist()
        series_names = df.columns[1:].tolist()

        c = (
            Bar()
            .add_xaxis(labels)
            .set_global_opts(title_opts=opts.TitleOpts(title=title))
        )
        
        for name in series_names:
            values = df[name].tolist()
            c.add_yaxis(name, values)

        return c.render_embed()
    except Exception as e:
        return f"Error generating bar chart: {str(e)}"

def generate_line_chart(title: str, data_csv: str) -> str:
    """
    Generates a line chart from CSV data and returns its HTML code.
    Assumes the first column is labels, and subsequent columns are data series.
    """
    try:
        df = pd.read_csv(StringIO(data_csv))
        
        labels = df.iloc[:, 0].tolist()
        series_names = df.columns[1:].tolist()

        c = (
            Line()
            .add_xaxis(labels)
            .set_global_opts(title_opts=opts.TitleOpts(title=title))
        )
        
        for name in series_names:
            values = df[name].tolist()
            c.add_yaxis(name, values)

        return c.render_embed()
    except Exception as e:
        return f"Error generating line chart: {str(e)}"

# 由於 py-echarts 組合圖的寫法會較為複雜，且 AI 判斷何時使用組合圖有難度
# 我們暫時先將「長條跟折線的組合圖」以及「折線跟折線的組合圖」作為進階功能
# 先專注於讓 AI 能正確生成多系列的單一圖表類型（多條折線、多個長條）。
# 當你成功運行後，我們可以再討論如何擴充這個功能。