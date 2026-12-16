#zoom func bro
import os
from tkinter import *
from tkinter import font
from tkinter import CENTER
from tkinter import ttk
from PIL import Image, ImageTk
from fractions import Fraction
import math

root = Tk()
root.title("Paint app w/zoom")
root.geometry("1512x782")

toolbar = Frame(root)
toolbar.pack(pady=(10, 5))

toolbar2 = Frame(root)
toolbar2.pack(pady=(0, 10))

current_tool = "line"

# Tracks which button currently "owns" the spinbox, so the spinbox can be
# reused by Equation / Polynomial / As Drawn Polynomial / Circle / Heart
# without them stepping on each other. One of: None, "line", "poly",
# "as_drawn", "circle", "heart", "heart_fit".
spinbox_mode = None


def button_clicked_oval():
    global current_tool
    current_tool = "oval"

def button_clicked_line():
    global current_tool
    current_tool = "line"

def button_clicked_eraser():
    global current_tool
    current_tool = "eraser"

def button_clicked_circle():
    global current_tool, spinbox_mode

    if spinbox.winfo_ismapped() and spinbox_mode == "circle":
        circle_equation()
        spinbox_mode = None
        return

    current_tool = "circle"
    spinbox_mode = "circle"
    spinbox.config(to=max(1, len(circle_coords)))
    spinbox.delete(0, END)
    spinbox.insert(0, "1")
    spinbox.pack(in_=toolbar2, side=LEFT, padx=10)


def button_clicked_heart():
    global current_tool, spinbox_mode

    # Second press while the spinbox is showing (and it's "our" spinbox):
    # print the equation for whichever drawn heart is selected, same
    # toggle pattern as Circle.
    if spinbox.winfo_ismapped() and spinbox_mode == "heart":
        heart_equation()
        spinbox_mode = None
        return

    current_tool = "heart"
    spinbox_mode = "heart"
    spinbox.config(to=max(1, len(heart_coords)))
    spinbox.delete(0, END)
    spinbox.insert(0, "1")
    spinbox.pack(in_=toolbar2, side=LEFT, padx=10)


def button_clicked_heart_fit():
    global spinbox_mode

    if spinbox.winfo_ismapped() and spinbox_mode == "heart_fit":
        as_drawn_heart()
        spinbox_mode = None
        return

    spinbox_mode = "heart_fit"
    spinbox.config(to=max(1, len(poly_strokes)))
    spinbox.delete(0, END)
    spinbox.insert(0, "1")
    spinbox.pack(in_=toolbar2, side=LEFT, padx=10)


spinbox = Spinbox(toolbar2, from_=1, to=1, width=5, font=("Trattatello", 20))


button_point = Button(toolbar,
                      text="Point",
                      command=button_clicked_oval,
                      activebackground="blue",
                      activeforeground="white",
                      anchor="center",
                      bd=3,
                      bg="lightgray",
                      cursor="star",
                      disabledforeground="gray",
                      fg="black",
                      font=("Trattatello", 20),
                      height=2,
                      highlightbackground="black",
                      highlightcolor="green",
                      highlightthickness=2,
                      justify="left",
                      overrelief="groove",
                      padx=10,
                      pady=5,
                      width=10,
                      wraplength=100)

button_point.pack(side=LEFT, padx=10)


button_line = Button(toolbar,
                     text="Line",
                     command=button_clicked_line,
                     activebackground="blue",
                     activeforeground="white",
                     anchor="center",
                     bd=3,
                     bg="lightgray",
                     cursor="star",
                     disabledforeground="gray",
                     fg="black",
                     font=("Trattatello", 20),
                     height=2,
                     highlightbackground="black",
                     highlightcolor="green",
                     highlightthickness=2,
                     justify="left",
                     overrelief="groove",
                     padx=10,
                     pady=5,
                     width=10,
                     wraplength=100)

button_line.pack(side=LEFT, padx=10)


button_eraser = Button(toolbar,
                       text="Eraser",
                       command=button_clicked_eraser,
                       activebackground="blue",
                       activeforeground="white",
                       anchor="center",
                       bd=3,
                       bg="lightgray",
                       cursor="star",
                       disabledforeground="gray",
                       fg="black",
                       font=("Trattatello", 20),
                       height=2,
                       highlightbackground="black",
                       highlightcolor="green",
                       highlightthickness=2,
                       justify="left",
                       overrelief="groove",
                       padx=10,
                       pady=5,
                       width=10,
                       wraplength=100)

button_eraser.pack(side=LEFT, padx=10)


button_circle = Button(toolbar,
                       text="Circle",
                       command=button_clicked_circle,
                       activebackground="blue",
                       activeforeground="white",
                       anchor="center",
                       bd=3,
                       bg="lightgray",
                       cursor="star",
                       disabledforeground="gray",
                       fg="black",
                       font=("Trattatello", 20),
                       height=2,
                       highlightbackground="black",
                       highlightcolor="green",
                       highlightthickness=2,
                       justify="left",
                       overrelief="groove",
                       padx=10,
                       pady=5,
                       width=10,
                       wraplength=100)

button_circle.pack(side=LEFT, padx=10)


button_heart = Button(toolbar,
                      text="Heart",
                      command=button_clicked_heart,
                      activebackground="blue",
                      activeforeground="white",
                      anchor="center",
                      bd=3,
                      bg="lightgray",
                      cursor="star",
                      disabledforeground="gray",
                      fg="black",
                      font=("Trattatello", 20),
                      height=2,
                      highlightbackground="black",
                      highlightcolor="green",
                      highlightthickness=2,
                      justify="left",
                      overrelief="groove",
                      padx=10,
                      pady=5,
                      width=10,
                      wraplength=100)

button_heart.pack(side=LEFT, padx=10)


button_heart_fit = Button(toolbar2,
                          text="As Drawn Heart",
                          command=button_clicked_heart_fit,
                          activebackground="blue",
                          activeforeground="white",
                          anchor="center",
                          bd=3,
                          bg="lightyellow",
                          cursor="star",
                          disabledforeground="gray",
                          fg="black",
                          font=("Trattatello", 16),
                          height=2,
                          highlightbackground="black",
                          highlightcolor="green",
                          highlightthickness=2,
                          justify="left",
                          overrelief="groove",
                          padx=10,
                          pady=5,
                          width=14,
                          wraplength=140)

button_heart_fit.pack(side=LEFT, padx=10)


# button_clicked_poly is intentionally doing double duty, same trick the
# Equation button already used: first press switches you into the poly
# drawing tool AND reveals the spinbox (so you can pick which drawn
# polynomial to analyze once you're done); pressing it again while the
# spinbox is showing (and it's still "our" spinbox) runs the actual
# root-reconstruction math on whichever stroke number is selected.
def button_clicked_poly():
    global current_tool, spinbox_mode

    if spinbox.winfo_ismapped() and spinbox_mode == "poly":
        poly_equation()
        spinbox_mode = None
        return

    current_tool = "poly"
    spinbox_mode = "poly"
    spinbox.config(to=max(1, len(poly_strokes)))
    spinbox.delete(0, END)
    spinbox.insert(0, "1")
    spinbox.pack(in_=toolbar2, side=LEFT, padx=10)


button_poly = Button(toolbar2,
                      text="Polynomial",
                      command=button_clicked_poly,
                      activebackground="blue",
                      activeforeground="white",
                      anchor="center",
                      bd=3,
                      bg="lightgray",
                      cursor="star",
                      disabledforeground="gray",
                      fg="black",
                      font=("Trattatello", 20),
                      height=2,
                      highlightbackground="black",
                      highlightcolor="green",
                      highlightthickness=2,
                      justify="left",
                      overrelief="groove",
                      padx=10,
                      pady=5,
                      width=10,
                      wraplength=100)

button_poly.pack(side=LEFT, padx=10)


# As Drawn Polynomial is a pure analysis button (like Equation), not a
# drawing tool -- it doesn't touch current_tool, it just reuses the same
# spinbox-toggle pattern to pick which already-drawn stroke to fit.
def button_clicked_as_drawn():
    global spinbox_mode

    if spinbox.winfo_ismapped() and spinbox_mode == "as_drawn":
        as_drawn_equation()
        spinbox_mode = None
        return

    spinbox_mode = "as_drawn"
    spinbox.config(to=max(1, len(poly_strokes)))
    spinbox.delete(0, END)
    spinbox.insert(0, "1")
    spinbox.pack(in_=toolbar2, side=LEFT, padx=10)


button_as_drawn = Button(toolbar2,
                         text="As Drawn Polynomial",
                         command=button_clicked_as_drawn,
                         activebackground="blue",
                         activeforeground="white",
                         anchor="center",
                         bd=3,
                         bg="lightyellow",
                         cursor="star",
                         disabledforeground="gray",
                         fg="black",
                         font=("Trattatello", 16),
                         height=2,
                         highlightbackground="black",
                         highlightcolor="green",
                         highlightthickness=2,
                         justify="left",
                         overrelief="groove",
                         padx=10,
                         pady=5,
                         width=14,
                         wraplength=140)

button_as_drawn.pack(side=LEFT, padx=10)


IMAGE_W = 1512
IMAGE_H = 782

width = IMAGE_W
height = IMAGE_H

origin_x = IMAGE_W / 2
origin_y = IMAGE_H / 2

pixels_per_x = IMAGE_W / 80
pixels_per_y = IMAGE_H / 40

scale = 1.0


def screen_to_math(x, y):
    math_x = (x - origin_x) / (pixels_per_x * scale)
    math_y = (origin_y - y) / (pixels_per_y * scale)
    return math_x, math_y


def math_to_screen(x, y):
    screen_x = origin_x + x * pixels_per_x * scale
    screen_y = origin_y - y * pixels_per_y * scale
    return screen_x, screen_y


line_coords = []
oval_coords = []
circle_coords = []     # list of (h, k, r) -- math-space center and radius
heart_coords = []       # list of (h, k, s) -- math-space center and size
poly_strokes = []      # list of strokes; each stroke is a list of (math_x, math_y) points
current_poly_stroke = None  # the stroke currently being drawn, or None

# Curves produced by "Polynomial" (root reconstruction) or "As Drawn
# Polynomial" (regression), plotted alongside the strokes. Each entry is
# (coeffs, color); coeffs is highest-degree-first, Fraction or float.
plotted_curves = []

w = Canvas(root, width=width, height=height, bg="#ffffff")
w.pack()

# NOTE: update this path to point at your own image file
IMAGE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Coordinate_Plane.png")
original_image = Image.open(IMAGE_PATH)

tk_img = None
preview = None

# drawing state
last_x = None
last_y = None
drawing = False

ERASER_RADIUS = 15  # pixels, fixed screen-space hit radius


def heart_points(h, k, s, steps=100):
    """Generates points along the implicit heart curve:

        ((x-h)/s)^2 + ((y-k)/s - cbrt(((x-h)/s)^2))^2 = 1

    Center (h, k), size s. Let u = (x-h)/s range over [-1, 1]; for each
    u, solve for the two y-branches (top and bottom of the heart), same
    approach as solving it by hand for a TI-84: y = k + s*(cbrt(u^2) +/-
    sqrt(1-u^2))."""

    def cbrt(v):
        # real cube root, including negative values (not needed here
        # since u^2 >= 0, but kept general/safe)
        return math.copysign(abs(v) ** (1 / 3), v)

    top = []
    bottom = []
    for i in range(steps + 1):
        u = -1 + 2 * i / steps
        under_root = 1 - u ** 2
        if under_root < 0:
            under_root = 0
        base = cbrt(u ** 2)
        root = math.sqrt(under_root)

        x = h + u * s
        y_top = k + (base + root) * s
        y_bottom = k + (base - root) * s

        top.append((x, y_top))
        bottom.append((x, y_bottom))

    # top branch left-to-right, then bottom branch right-to-left, so the
    # curve traces a single continuous outline instead of jumping around
    return top + list(reversed(bottom))


def heart_error(stroke, h, k, s):
    """Sum of squared distances from each drawn point to the nearest
    point on a candidate heart curve (h, k, s)."""
    curve = heart_points(h, k, s, steps=150)
    total = 0.0
    for (mx, my) in stroke:
        best = min((mx - cx) ** 2 + (my - cy) ** 2 for (cx, cy) in curve)
        total += best
    return total


def fit_heart(stroke):
    """Coordinate descent: start from a rough geometric guess, then
    nudge h, k, s in each direction, keeping whichever change reduces
    error, shrinking the step size whenever nothing improves. This plays
    the same role your linear solve_linear_system plays for polynomials
    -- except h, k, s enter the heart's equation nonlinearly (inside a
    cube root and a square root), so no direct matrix solve is possible
    here."""
    xs = [p[0] for p in stroke]
    ys = [p[1] for p in stroke]

    h = (min(xs) + max(xs)) / 2
    k = (min(ys) + max(ys)) / 2
    s = max(0.1, (max(xs) - min(xs)) / 2)

    step = max(0.1, s * 0.5)
    best_err = heart_error(stroke, h, k, s)

    for _ in range(80):
        improved = False
        for dh, dk, ds in [(step, 0, 0), (-step, 0, 0),
                           (0, step, 0), (0, -step, 0),
                           (0, 0, step), (0, 0, -step)]:
            nh, nk, ns = h + dh, k + dk, max(0.1, s + ds)
            err = heart_error(stroke, nh, nk, ns)
            if err < best_err:
                best_err, h, k, s = err, nh, nk, ns
                improved = True
        if not improved:
            step *= 0.5
        if step < 1e-3:
            break

    return h, k, s


def as_drawn_heart():
    """Triggered by As Drawn Heart: fits h, k, s to whichever poly_strokes
    entry is selected via coordinate descent, then adds it to
    heart_coords so redraw() displays the fitted heart curve."""
    idx = int(spinbox.get())

    if idx < 1 or idx > len(poly_strokes):
        print("That stroke does not exist.")
        spinbox.pack_forget()
        return

    stroke = poly_strokes[idx - 1]

    if len(stroke) < 6:
        print("Not enough points on that stroke to fit a heart.")
        spinbox.pack_forget()
        return

    h, k, s = fit_heart(stroke)
    print(f"Fitted heart: center=({round(h,2)}, {round(k,2)}), size={round(s,2)}")

    heart_coords.append((h, k, s))
    redraw()

    spinbox.pack_forget()
    spinbox.delete(0, END)
    spinbox.insert(0, "1")


def erase_near(event):
    """Remove any stored line/oval/poly-stroke-point/circle/heart -- or
    plotted equation curve -- whose screen-space position is within
    ERASER_RADIUS pixels of the cursor."""
    global line_coords, oval_coords, poly_strokes, plotted_curves, circle_coords, heart_coords

    ex, ey = event.x, event.y

    def line_hit(line):
        x1, y1, x2, y2 = line
        sx1, sy1 = math_to_screen(x1, y1)
        sx2, sy2 = math_to_screen(x2, y2)
        dx, dy = sx2 - sx1, sy2 - sy1
        if dx == 0 and dy == 0:
            dist = ((ex - sx1) ** 2 + (ey - sy1) ** 2) ** 0.5
        else:
            t = max(0, min(1, ((ex - sx1) * dx + (ey - sy1) * dy) / (dx * dx + dy * dy)))
            px, py = sx1 + t * dx, sy1 + t * dy
            dist = ((ex - px) ** 2 + (ey - py) ** 2) ** 0.5
        return dist <= ERASER_RADIUS

    def oval_hit(oval):
        x1, y1 = oval
        sx1, sy1 = math_to_screen(x1, y1)
        dist = ((ex - sx1) ** 2 + (ey - sy1) ** 2) ** 0.5
        return dist <= ERASER_RADIUS

    def point_hit(mx, my):
        sx, sy = math_to_screen(mx, my)
        dist = ((ex - sx) ** 2 + (ey - sy) ** 2) ** 0.5
        return dist <= ERASER_RADIUS

    def curve_hit(coeffs):
        # Same idea as the others, just sampled: walk the curve across
        # whatever's currently visible and see if any sampled point on
        # it lands within the eraser's radius of the cursor.
        x_min, _ = screen_to_math(0, height / 2)
        x_max, _ = screen_to_math(width, height / 2)
        steps = 100
        for i in range(steps + 1):
            x = x_min + (x_max - x_min) * i / steps
            y = eval_poly(coeffs, x)
            sx, sy = math_to_screen(x, y)
            dist = ((ex - sx) ** 2 + (ey - sy) ** 2) ** 0.5
            if dist <= ERASER_RADIUS:
                return True
        return False

    def stroke_hit(stroke):
        return any(point_hit(mx, my) for (mx, my) in stroke)

    def circle_hit(circle):
        # Distance from the cursor to the circle's *edge*, not its center,
        # so clicking anywhere on the ring erases it -- same feel as
        # erasing a line by touching it anywhere along its length.
        h, k, r = circle
        sh, sk = math_to_screen(h, k)
        # Screen-space radius differs per axis since pixels_per_x !=
        # pixels_per_y -- approximate the ring's on-screen distance using
        # the average of the two axis scales.
        avg_pixels_per_unit = (pixels_per_x + pixels_per_y) / 2 * scale
        sr = r * avg_pixels_per_unit
        dist_to_center = ((ex - sh) ** 2 + (ey - sk) ** 2) ** 0.5
        return abs(dist_to_center - sr) <= ERASER_RADIUS

    def heart_hit(heart):
        # Same sampled-curve trick as curve_hit: walk the heart's outline
        # in math space, convert each sampled point to screen space, and
        # see if any of them land within the eraser's radius.
        h, k, s = heart
        pts = heart_points(float(h), float(k), float(s), steps=80)
        for (mx, my) in pts:
            sx, sy = math_to_screen(mx, my)
            dist = ((ex - sx) ** 2 + (ey - sy) ** 2) ** 0.5
            if dist <= ERASER_RADIUS:
                return True
        return False

    line_coords = [l for l in line_coords if not line_hit(l)]
    oval_coords = [o for o in oval_coords if not oval_hit(o)]
    plotted_curves = [pc for pc in plotted_curves if not curve_hit(pc[0])]
    poly_strokes = [s for s in poly_strokes if not stroke_hit(s)]
    circle_coords = [c for c in circle_coords if not circle_hit(c)]
    heart_coords = [hc for hc in heart_coords if not heart_hit(hc)]


def eval_poly(coeffs, x):
    """Evaluate a polynomial given as [highest, ..., constant] at x."""
    degree = len(coeffs) - 1
    result = 0.0
    for i, c in enumerate(coeffs):
        result += float(c) * (x ** (degree - i))
    return result


def redraw():
    global tk_img
    new_size = (max(1, int(width * scale)), max(1, int(height * scale)))
    img = original_image.resize(new_size, Image.Resampling.LANCZOS)
    tk_img = ImageTk.PhotoImage(img)

    w.delete("all")

    # Anchor the image so it zooms around the canvas center (origin),
    # not around the top-left corner.
    img_x = origin_x - (width / 2) * scale
    img_y = origin_y - (height / 2) * scale
    w.create_image(img_x, img_y, image=tk_img, anchor=NW, tags="img")
    w.tag_lower("img")

    for line in line_coords:
        x1, y1, x2, y2 = line
        sx1, sy1 = math_to_screen(x1, y1)
        sx2, sy2 = math_to_screen(x2, y2)
        w.create_line(sx1, sy1, sx2, sy2, fill="red", width=max(1, 5 * scale))

    for point in oval_coords:
        x1, y1 = point
        sx1, sy1 = math_to_screen(x1, y1)
        r = max(3, 5 * scale)
        w.create_oval(sx1 - r, sy1 - r, sx1 + r, sy1 + r, fill="red")
        w.create_text(sx1, sy1, text=f"({round(x1,1)}, {round(y1,1)})",
                       fill="black", anchor="se")

    for (h, k, r) in circle_coords:
        sh, sk = math_to_screen(h, k)
        # Radius must be converted per-axis since pixels_per_x != pixels_per_y
        # -- using the same scale for both would draw a slightly squashed
        # ellipse instead of a true circle.
        rx = r * pixels_per_x * scale
        ry = r * pixels_per_y * scale
        w.create_oval(sh - rx, sk - ry, sh + rx, sk + ry,
                      outline="red", width=max(1, 2 * scale))

    for (h, k, s) in heart_coords:
        pts = heart_points(float(h), float(k), float(s))
        screen_pts = [c for (mx, my) in pts for c in math_to_screen(mx, my)]
        if len(screen_pts) >= 4:
            w.create_line(*screen_pts, fill="red", width=max(1, 2 * scale), smooth=True)

    for stroke in poly_strokes:
        screen_pts = [c for (mx, my) in stroke for c in math_to_screen(mx, my)]
        if len(screen_pts) >= 4:
            w.create_line(*screen_pts, fill="green", width=max(2, 3 * scale),
                          capstyle=ROUND, smooth=True)

    # Redraw any reconstructed/regressed equations on top, sampled across
    # whatever's currently visible so they stay lined up through zoom/pan.
    if plotted_curves:
        x_min, _ = screen_to_math(0, height / 2)
        x_max, _ = screen_to_math(width, height / 2)
        steps = 200
        for coeffs, color in plotted_curves:
            pts = []
            for i in range(steps + 1):
                x = x_min + (x_max - x_min) * i / steps
                y = eval_poly(coeffs, x)
                pts.extend(math_to_screen(x, y))
            if len(pts) >= 4:
                w.create_line(*pts, fill=color, width=max(1, 2 * scale))


def plot_curve(coeffs, color):
    """Store a polynomial so redraw() draws it, then redraw immediately."""
    plotted_curves.append((list(coeffs), color))
    redraw()


def format_circle(h, k, r):
    """(x - h)^2 + (y - k)^2 = r^2, written with the correct sign per term
    (avoids ugly '+ -3' output when h or k is negative)."""
    x_term = f"(x - {h})^2" if h >= 0 else f"(x + {-h})^2"
    y_term = f"(y - {k})^2" if k >= 0 else f"(y + {-k})^2"
    r2 = r * r
    return f"{x_term} + {y_term} = {r2}"


def circle_equation():
    """Triggered by pressing Circle a second time (spinbox already
    showing): prints the equation for whichever circle number is
    selected. Circles are already fully known the moment they're drawn
    (unlike Polynomial, which has to analyze the whole stroke), so this
    just looks the picked one up and reports it -- same spinbox pattern
    as everywhere else, for consistency."""
    idx = int(spinbox.get())

    if idx < 1 or idx > len(circle_coords):
        print("That circle does not exist.")
        spinbox.pack_forget()
        return

    h, k, r = circle_coords[idx - 1]
    print(format_circle(h, k, r))

    spinbox.pack_forget()
    spinbox.delete(0, END)
    spinbox.insert(0, "1")


def format_heart(h, k, s):
    """Implicit Cartesian heart equation, scaled by s and centered at
    (h, k):

        ((x-h)/s)^2 + ((y-k)/s - cbrt(((x-h)/s)^2))^2 = 1

    Written with correct sign per term (avoids ugly '+ -3' output when
    h or k is negative), same convention as format_circle."""
    x_term = f"(x - {h})" if h >= 0 else f"(x + {-h})"
    y_term = f"(y - {k})" if k >= 0 else f"(y + {-k})"
    return (
        f"(({x_term}) / {s})^2 + "
        f"(({y_term}) / {s} - ((({x_term}) / {s})^2)^(1/3))^2 = 1"
    )

def format_heart_desmos(h, k, s):
    """Same implicit heart equation as format_heart, but written in
    Desmos LaTeX syntax so it can be pasted directly into a Desmos
    expression box to visually double-check against the drawn heart."""
    h_term = f"x-{h}" if h >= 0 else f"x+{-h}"
    k_term = f"y-{k}" if k >= 0 else f"y+{-k}"
    return (
        f"\\left(\\frac{{{h_term}}}{{{s}}}\\right)^2+"
        f"\\left(\\frac{{{k_term}}}{{{s}}}-"
        f"\\sqrt[3]{{\\left(\\frac{{{h_term}}}{{{s}}}\\right)^2}}\\right)^2=1"
    )

def heart_equation():
    """Triggered by pressing Heart a second time (spinbox already
    showing): prints the implicit equation for whichever drawn heart
    number is selected. Hearts are already fully known the moment
    they're drawn (center + size), so -- like circle_equation -- this
    just looks the picked one up and reports it."""
    idx = int(spinbox.get())

    if idx < 1 or idx > len(heart_coords):
        print("That heart does not exist.")
        spinbox.pack_forget()
        return

    h, k, s = heart_coords[idx - 1]
    print(format_heart(h, k, s))
    print("Desmos:")
    print(format_heart_desmos(h, k, s))

    spinbox.pack_forget()
    spinbox.delete(0, END)
    spinbox.insert(0, "1")


def snap(value, max_denominator=6):
    """Snap a noisy float from a hand-drawn stroke to the nearest clean
    fraction (e.g. -1.4831 -> -3/2), since freehand points are never exact."""
    return Fraction(value).limit_denominator(max_denominator)


def multiply_by_linear(coeffs, r):
    """Multiply a polynomial (coeffs, highest degree first) by (x - r)."""
    new_coeffs = [Fraction(0)] * (len(coeffs) + 1)
    for i, c in enumerate(coeffs):
        new_coeffs[i] += c
        new_coeffs[i + 1] += -r * c
    return new_coeffs


def format_polynomial(coeffs):
    degree = len(coeffs) - 1
    terms = []
    for i, c in enumerate(coeffs):
        if c == 0:
            continue
        power = degree - i
        if power == 0:
            terms.append(f"{c}")
        elif power == 1:
            terms.append(f"{c}x" if c != 1 and c != -1 else ("x" if c == 1 else "-x"))
        else:
            terms.append(f"{c}x^{power}" if c != 1 and c != -1 else (f"x^{power}" if c == 1 else f"-x^{power}"))
    if not terms:
        return "y = 0"
    result = terms[0]
    for t in terms[1:]:
        if t.startswith("-"):
            result += f" - {t[1:]}"
        else:
            result += f" + {t}"
    return f"y = {result}"


def format_polynomial_float(coeffs, decimals=4):
    """Same idea as format_polynomial, but for plain float coefficients
    (used by the least-squares fit, which has no reason to be a clean
    fraction)."""
    degree = len(coeffs) - 1
    terms = []
    for i, c in enumerate(coeffs):
        c = round(c, decimals)
        if c == 0:
            continue
        power = degree - i
        if power == 0:
            terms.append(f"{c}")
        elif power == 1:
            terms.append(f"{c}x")
        else:
            terms.append(f"{c}x^{power}")
    if not terms:
        return "y = 0"
    result = terms[0]
    for t in terms[1:]:
        if t.startswith("-"):
            result += f" - {t[1:]}"
        else:
            result += f" + {t}"
    return f"y = {result}"


ROOT_MERGE_DISTANCE = 1.0  # math-units; roots closer than this are treated as one (mouse jitter)


def dedupe_roots(raw_roots):
    """Merge roots that landed suspiciously close together -- almost
    always mouse jitter wobbling across y=0 multiple times at what's
    really a single crossing, not several distinct roots."""
    if not raw_roots:
        return []
    ordered = sorted(raw_roots)
    merged = [[ordered[0]]]
    for r in ordered[1:]:
        if r - merged[-1][-1] <= ROOT_MERGE_DISTANCE:
            merged[-1].append(r)
        else:
            merged.append([r])
    return [sum(group) / len(group) for group in merged]


def find_roots_and_z(points):
    """Walks one stroke's points looking for sign changes in y (roots)
    and in x (the y-intercept, z), same interpolation trick as before --
    just run once, after the fact, on whichever stroke got picked in the
    spinbox, instead of live during every mouse-move."""
    roots = []
    z = None
    for i in range(1, len(points)):
        prev_mx, prev_my = points[i - 1]
        mx, my = points[i]

        if prev_my == 0:
            roots.append(round(prev_mx, 2))
        elif prev_my * my < 0:
            t = prev_my / (prev_my - my)
            roots.append(round(prev_mx + t * (mx - prev_mx), 2))

        if prev_mx == 0:
            z = round(prev_my, 2)
        elif prev_mx * mx < 0:
            t = prev_mx / (prev_mx - mx)
            z = round(prev_my + t * (my - prev_my), 2)
    return roots, z


def poly_equation():
    """Triggered by pressing Polynomial a second time (spinbox already
    showing): reconstructs the equation for whichever stroke number is
    selected, using the roots + y-intercept trick, then plots it."""
    idx = int(spinbox.get())

    if idx < 1 or idx > len(poly_strokes):
        print("That polynomial does not exist.")
        spinbox.pack_forget()
        return

    stroke = poly_strokes[idx - 1]
    roots, z = find_roots_and_z(stroke)

    if not roots:
        print("No roots found -- make sure that curve crosses the x-axis.")
        spinbox.pack_forget()
        return
    if z is None:
        print("No y-intercept found -- make sure that curve spans x = 0.")
        spinbox.pack_forget()
        return

    deduped = dedupe_roots(roots)
    roots_snapped = [snap(r) for r in deduped]
    z_snapped = snap(z)

    c = Fraction(1)
    for r in roots_snapped:
        c *= (Fraction(0) - r)

    if c == 0:
        print("Error: one of the roots is at x = 0, can't solve for a this way.")
        spinbox.pack_forget()
        return

    a = z_snapped / c

    coeffs = [Fraction(1)]
    for r in roots_snapped:
        coeffs = multiply_by_linear(coeffs, r)
    coeffs = [a * c for c in coeffs]

    print(f"Roots used (snapped): {roots_snapped}")
    print(f"y-intercept (z): {z_snapped}")
    print(format_polynomial(coeffs))

    plot_curve(coeffs, "blue")

    spinbox.pack_forget()
    spinbox.delete(0, END)
    spinbox.insert(0, "1")


def solve_linear_system(A, b):
    """Plain Gaussian elimination with partial pivoting -- no numpy, just
    enough linear algebra to solve the normal equations below."""
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]

    for col in range(n):
        pivot_row = max(range(col, n), key=lambda r: abs(M[r][col]))
        M[col], M[pivot_row] = M[pivot_row], M[col]

        pivot_val = M[col][col]
        if abs(pivot_val) < 1e-12:
            continue

        for r in range(col + 1, n):
            factor = M[r][col] / pivot_val
            for c in range(col, n + 1):
                M[r][c] -= factor * M[col][c]

    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))
        x[i] = s / M[i][i] if abs(M[i][i]) > 1e-12 else 0.0
    return x


def polynomial_least_squares(points, degree):
    """Fits a degree-N polynomial straight through the stroke's points by
    least squares (via the normal equations), instead of forcing it
    through specific roots/intercept -- so the hump and dip land where
    you actually drew them, at the cost of not hitting the intercepts
    exactly."""
    n = degree + 1
    ATA = [[0.0] * n for _ in range(n)]
    ATy = [0.0] * n

    for mx, my in points:
        powers = [mx ** (degree - i) for i in range(n)]
        for i in range(n):
            for j in range(n):
                ATA[i][j] += powers[i] * powers[j]
            ATy[i] += powers[i] * my

    return solve_linear_system(ATA, ATy)


def as_drawn_equation():
    """Triggered by As Drawn Polynomial: fits a cubic to every point of
    the selected stroke (not just its roots/intercept) and plots it."""
    idx = int(spinbox.get())

    if idx < 1 or idx > len(poly_strokes):
        print("That polynomial does not exist.")
        spinbox.pack_forget()
        return

    stroke = poly_strokes[idx - 1]

    if len(stroke) < 4:
        print("Not enough points on that stroke to fit a cubic.")
        spinbox.pack_forget()
        return

    coeffs = polynomial_least_squares(stroke, degree=3)
    print(format_polynomial_float(coeffs))

    plot_curve(coeffs, "purple")

    spinbox.pack_forget()
    spinbox.delete(0, END)
    spinbox.insert(0, "1")


def start(event):
    global last_x, last_y, drawing, current_poly_stroke
    last_x = event.x
    last_y = event.y
    drawing = True

    if current_tool == "eraser":
        erase_near(event)
        redraw()
    elif current_tool == "poly":
        current_poly_stroke = [screen_to_math(event.x, event.y)]


def paint(event):
    """Live preview while dragging. Eraser acts continuously; line/oval/
    circle/heart only show a preview and don't get stored until release."""
    global preview, last_x, last_y

    if not drawing or last_x is None:
        return

    if current_tool == "eraser":
        erase_near(event)
        redraw()
        return

    if current_tool == "poly":
        # Freehand draw: connect last point to this point, like a basic
        # sketchpad, but store math coords so it survives zoom/pan. Root
        # and y-intercept detection now happen later (see
        # find_roots_and_z), once you pick a stroke via the spinbox --
        # not live here -- so it works per-stroke instead of getting
        # mixed together across your whole drawing session.
        w.create_line(last_x, last_y, event.x, event.y,
                      fill="green", width=max(2, 3 * scale), capstyle=ROUND)

        mx, my = screen_to_math(event.x, event.y)
        current_poly_stroke.append((mx, my))
        last_x = event.x
        last_y = event.y
        return

    if preview:
        w.delete(preview)
        preview = None

    if current_tool == "line":
        preview = w.create_line(last_x, last_y, event.x, event.y,
                                 fill="red", width=max(1, 5 * scale))
    elif current_tool == "oval":
        r = max(3, 5 * scale)
        preview = w.create_oval(last_x - r, last_y - r, last_x + r, last_y + r, fill="red")
    elif current_tool == "circle":
        # Match finish()'s logic exactly: treat the two dragged points as
        # diametrically opposite points on the circle (center = midpoint,
        # radius = half the distance between them) -- not bounding-box
        # corners. Done in screen space here since it's just a live visual.
        cx = (last_x + event.x) / 2
        cy = (last_y + event.y) / 2
        r = ((event.x - last_x) ** 2 + (event.y - last_y) ** 2) ** 0.5 / 2
        preview = w.create_oval(cx - r, cy - r, cx + r, cy + r, outline="red", width=2)
    elif current_tool == "heart":
        # Same center/size convention as circle: the two dragged points
        # define the center (midpoint) and the size (half the distance
        # between them). Uses the same implicit-curve solve as
        # heart_points, just done in screen-ish math units directly for
        # the live preview.
        cx = (last_x + event.x) / 2
        cy = (last_y + event.y) / 2
        r = ((event.x - last_x) ** 2 + (event.y - last_y) ** 2) ** 0.5 / 2

        def cbrt(v):
            return math.copysign(abs(v) ** (1 / 3), v)

        top = []
        bottom = []
        steps = 40
        for i in range(steps + 1):
            u = -1 + 2 * i / steps
            under_root = max(0.0, 1 - u ** 2)
            base = cbrt(u ** 2)
            root = math.sqrt(under_root)
            px = cx + u * r
            top.append((px, cy - (base + root) * r))
            bottom.append((px, cy - (base - root) * r))
        # note: screen y grows downward, so we subtract instead of add
        # to keep the preview oriented the same way as math_to_screen

        pts = []
        for (px, py) in top + list(reversed(bottom)):
            pts.extend((px, py))
        preview = w.create_line(*pts, fill="red", width=2, smooth=True)


def finish(event):
    global preview, drawing, last_x, last_y, current_poly_stroke

    if not drawing or last_x is None:
        return

    if current_tool == "eraser":
        erase_near(event)
        drawing = False
        last_x = None
        last_y = None
        redraw()
        return

    if current_tool == "poly":
        if current_poly_stroke and len(current_poly_stroke) >= 2:
            poly_strokes.append(current_poly_stroke)
            if spinbox.winfo_ismapped() and spinbox_mode in ("poly", "as_drawn", "heart_fit"):
                spinbox.config(to=len(poly_strokes))
        current_poly_stroke = None
        drawing = False
        last_x = None
        last_y = None
        redraw()
        return

    mx1, my1 = screen_to_math(last_x, last_y)
    mx2, my2 = screen_to_math(event.x, event.y)

    if current_tool == "line":
        line_coords.append((round(mx1), round(my1), round(mx2), round(my2)))
        spinbox.config(to=len(line_coords))
    elif current_tool == "oval":
        oval_coords.append((mx1, my1))
    elif current_tool == "circle":
        # Treat the two dragged points as diametrically opposite points on
        # the circle (not corners of a bounding box) -- this works no
        # matter where on the circle you click, unlike requiring the exact
        # topmost point. Center = their midpoint; radius = half their
        # distance, computed in MATH units (not screen pixels), since
        # pixels_per_x != pixels_per_y in this app.
        h = (mx1 + mx2) / 2
        k = (my1 + my2) / 2
        r = ((mx2 - mx1) ** 2 + (my2 - my1) ** 2) ** 0.5 / 2

        if r > 0:
            h_snapped = snap(h)
            k_snapped = snap(k)
            r_snapped = snap(r)
            circle_coords.append((h_snapped, k_snapped, r_snapped))
            if spinbox.winfo_ismapped() and spinbox_mode == "circle":
                spinbox.config(to=len(circle_coords))
    elif current_tool == "heart":
        # Same convention as circle: center = midpoint of the drag, size =
        # half the distance between the two points, in MATH units.
        h = (mx1 + mx2) / 2
        k = (my1 + my2) / 2
        s = ((mx2 - mx1) ** 2 + (my2 - my1) ** 2) ** 0.5 / 2

        if s > 0:
            h_snapped = snap(h)
            k_snapped = snap(k)
            s_snapped = snap(s)
            heart_coords.append((h_snapped, k_snapped, s_snapped))
            if spinbox.winfo_ismapped() and spinbox_mode == "heart":
                spinbox.config(to=len(heart_coords))

    if preview:
        w.delete(preview)
        preview = None

    drawing = False
    last_x = None
    last_y = None
    redraw()


def zoom_at(mouse_x, mouse_y, factor):
    global scale, origin_x, origin_y

    old_scale = scale
    new_scale = scale * factor
    new_scale = max(1, min(3, new_scale))

    if new_scale == old_scale:
        return

    # Keep the math point currently under the cursor fixed on screen
    # by shifting the origin to compensate for the scale change.
    ratio = new_scale / old_scale
    origin_x = mouse_x - (mouse_x - origin_x) * ratio
    origin_y = mouse_y + (origin_y - mouse_y) * ratio

    scale = new_scale
    redraw()


def zoom_in(event=None):
    if event is None:
        zoom_at(width / 2, height / 2, 1.05)
    else:
        zoom_at(event.x, event.y, 1.05)


def zoom_out(event=None):
    if event is None:
        zoom_at(width / 2, height / 2, 1 / 1.05)
    else:
        zoom_at(event.x, event.y, 1 / 1.05)


w.bind("<MouseWheel>", lambda e: zoom_in(e) if e.delta > 0 else zoom_out(e))
w.bind("<Button-1>", start)
w.bind("<B1-Motion>", paint)
w.bind("<ButtonRelease-1>", finish)

redraw()


def monitor():
    if line_coords:
        print(len(line_coords))
        print(line_coords[-1])
    root.after(10000, monitor)


monitor()

if line_coords:
    print(line_coords[-1])
else:
    print("No lines stored yet")


def line_equation():
    x = int(spinbox.get())

    if x > len(line_coords) or x < 1:
        print("That line does not exist.")
        return

    if line_coords:
        mx1, my1, mx2, my2 = line_coords[x-1]

        if mx2 == mx1:
            print(f"The line is: x = {mx1}")
            return

        s = Fraction((my2 - my1)/(mx2 - mx1)).limit_denominator()
        b = Fraction(my1).limit_denominator() - s * Fraction(mx1).limit_denominator()

        print(f"The line is: y = {s}x + {b}")

        spinbox.pack_forget()
        spinbox.delete(0, END)
        spinbox.insert(0, "1")


def equation_clicked():
    global spinbox_mode

    if spinbox.winfo_ismapped() and spinbox_mode == "line":
        line_equation()
        spinbox_mode = None
    else:
        spinbox_mode = "line"
        spinbox.config(to=max(1, len(line_coords)))
        spinbox.pack(in_=toolbar2, side=LEFT, padx=10)


button_equation = Button(toolbar2,
                         text="Equation",
                         command=equation_clicked,
                         activebackground="blue",
                         activeforeground="white",
                         anchor="center",
                         bd=3,
                         bg="lightgray",
                         cursor="star",
                         disabledforeground="gray",
                         fg="black",
                         font=("Trattatello", 20),
                         height=2,
                         highlightbackground="black",
                         highlightcolor="green",
                         highlightthickness=2,
                         justify="left",
                         overrelief="groove",
                         padx=10,
                         pady=5,
                         width=10,
                         wraplength=100)

button_equation.pack(side=LEFT, padx=10)


Label(root, text="Click and drag to draw").pack()
root.mainloop()

