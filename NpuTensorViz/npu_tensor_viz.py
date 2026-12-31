import io

import matplotlib.pyplot as plt
import numpy as np
from flask import Flask, request, send_file

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # 사용자가 입력한 텐서 shape 받기 (예: "3,4")
        shape_str = request.form.get("shape", "")
        try:
            shape = tuple(int(x.strip()) for x in shape_str.split(",") if x.strip())
            # 올바른 shape가 입력되지 않으면 예외 발생
            if len(shape) != 2:
                return "현재는 2차원 텐서만 지원합니다. 예: 3,4", 400
        except Exception as e:
            return f"입력 형식 오류: {e}", 400

        # NumPy 배열 생성 (임의의 값 사용)
        arr = np.random.randn(*shape)
        # NumPy는 기본적으로 바이트 단위로 stride를 저장하므로, itemsize로 나눠 element 단위 stride 계산
        element_strides = tuple(s // arr.itemsize for s in arr.strides)

        # 메모리 인덱스(연속 메모리 배치 가정)를 계산하여 2D 배열 생성
        offsets = np.empty(shape, dtype=int)
        for idx, _ in np.ndenumerate(arr):
            offsets[idx] = np.ravel_multi_index(idx, shape)

        # matplotlib를 이용하여 표 형태의 시각화 생성 (각 셀에 메모리 인덱스 표시)
        fig, ax = plt.subplots(figsize=(max(3, shape[1]), max(3, shape[0])))
        ax.axis("off")
        # 각 셀에 해당하는 텍스트 데이터 생성
        table_data = [
            [str(offsets[i, j]) for j in range(shape[1])] for i in range(shape[0])
        ]
        # 표를 그리기
        table = ax.table(cellText=table_data, loc="center", cellLoc="center")
        table.scale(1, 2)
        title_str = f"Tensor Shape: {shape}\nElement Strides: {element_strides}"
        ax.set_title(title_str, fontweight="bold")
        plt.tight_layout()

        # 이미지를 메모리 버퍼에 저장하여 클라이언트에 전송
        buf = io.BytesIO()
        plt.savefig(buf, format="png")
        buf.seek(0)
        plt.close(fig)
        return send_file(buf, mimetype="image/png")

    # GET 요청 시 입력 폼을 보여줌
    return """
    <html>
      <head>
        <title>Tensor Stride Visualizer</title>
      </head>
      <body>
        <h1>Tensor Stride Visualizer</h1>
        <p>Tensor Shape를 콤마로 구분해서 입력하세요 (예: 3,4)</p>
        <form method="post">
          <input type="text" name="shape" placeholder="3,4">
          <input type="submit" value="시각화">
        </form>
      </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
