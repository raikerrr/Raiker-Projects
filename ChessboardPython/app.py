from flask import Flask, render_template, send_file
import matplotlib.pyplot as plt
import numpy as np
import io

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chessboard.png")
def chessboard_image():
    dx, dy = 0.015, 0.05
    x = np.arange(-4.0, 4.0, dx)
    y = np.arange(-4.0, 4.0, dy)
    X, Y = np.meshgrid(x, y)
    extent = np.min(x), np.max(x), np.min(y), np.max(y)

    z1 = np.add.outer(range(8), range(8)) % 2
    z2 = (1 - X / 2 + X ** 5 + Y ** 6) * np.exp(-(X ** 2 + Y ** 2))

    fig, ax = plt.subplots()
    ax.imshow(z1, cmap="binary_r", interpolation="nearest", extent=extent, alpha=1)
    ax.imshow(z2, alpha=0.7, interpolation="bilinear", extent=extent)
    ax.set_title("Chess Board with Python")
    ax.axis('off')

    # Save plot to BytesIO object
    img = io.BytesIO()
    plt.savefig(img, format='png', bbox_inches='tight')
    plt.close(fig)
    img.seek(0)

    return send_file(img, mimetype='image/png')

if __name__ == "__main__":
    app.run(debug=True)
