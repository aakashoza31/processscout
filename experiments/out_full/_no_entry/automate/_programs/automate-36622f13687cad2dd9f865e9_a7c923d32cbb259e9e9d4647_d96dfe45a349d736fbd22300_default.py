import sand3d as s3d


def star_press():
    base = base_body()
    star_slider = slider(base, "star_slider", x=0.53, y=-0.83, z=12.73)
    return s3d.assembly("star_press", base, star_slider, star_slider=star_slider)


def slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    slider_part = s3d.at(star_slider_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", slider_part, frame, kind="prismatic", range=(-114.1, 0))
    return slider_part


def base_body():
    piece = star_base_plate("base_piece")
    piece = s3d.transform(piece, z=12.73, rx=180, rz=180)
    return s3d.group("base", piece)


def star_slider_body(name):
    piece = star_insert(f"{name}_piece")
    piece = s3d.transform(piece, x=1.31, y=22.52, z=107.76, rx=180, rz=180)
    return s3d.group(name, piece)


def star_base_plate(name, width=355.6, depth=355.6, thickness=25.4):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    return underside_relief(plate, width, depth, thickness)


def underside_relief(plate, width, depth, thickness):
    relief_width = width * 0.60
    relief_depth = depth * 0.60
    cutter_height = thickness * 0.32
    cutter = s3d.extrude("relief_tool", s3d.rect(relief_width, relief_depth, r=thickness * 0.6), cutter_height)
    cutter = s3d.at(cutter, z=-thickness / 2)
    return s3d.cut(plate, cutter)


def star_insert(name, w=249.71, d=270.84, t=12.7):
    plate = s3d.extrude(name, star_outline(w, d - 2 * t), t, taper=35)
    return s3d.at(plate, y=-t, z=-t / 2)


def star_outline(w, h):
    arms = [
        [(-0.11, 0.15), (-0.08, 0.36), (-0.04, 0.49), (0.02, 0.49), (0.07, 0.36), (0.14, 0.14)],
        [(0.14, 0.14), (0.31, 0.18), (0.45, 0.21), (0.50, 0.16), (0.46, 0.06), (0.35, -0.04), (0.21, -0.12)],
        [(0.21, -0.12), (0.25, -0.23), (0.34, -0.41), (0.33, -0.49), (0.24, -0.48), (0.06, -0.36), (-0.01, -0.28)],
        [
            (-0.01, -0.28),
            (-0.14, -0.39),
            (-0.28, -0.50),
            (-0.33, -0.48),
            (-0.32, -0.34),
            (-0.26, -0.17),
            (-0.21, -0.10),
        ],
        [(-0.21, -0.10), (-0.32, -0.01), (-0.47, 0.08), (-0.50, 0.15), (-0.43, 0.20), (-0.29, 0.21), (-0.11, 0.15)],
    ]
    pts = []
    for arm in arms:
        a, b = arm[0], arm[1]
        pts.append((a[0] * w, a[1] * h))
        pts.append(((a[0] + (b[0] - a[0]) * 0.05) * w, (a[1] + (b[1] - a[1]) * 0.05) * h))
        pts.extend([(x * w, y * h) for x, y in arm[1:-1]])
        a, b = arm[-1], arm[-2]
        pts.append(((a[0] + (b[0] - a[0]) * 0.05) * w, (a[1] + (b[1] - a[1]) * 0.05) * h))
    return s3d.spline(pts, loop=True)
