import sand3d as s3d


def sliding_plate_mechanism():
    base_plate = base_plate_body()
    sliding_plate = plate(base_plate, "sliding_plate", x=42.13, y=19.11, z=47.58)
    upper_left_slider = slider(sliding_plate, "upper_left_slider", x=-15.88, y=-28.93, rx=180)
    lower_left_slider = slider(sliding_plate, "lower_left_slider", x=-27.1, y=0.4, range=(-29.6, 0))
    middle_left_slider = slider(sliding_plate, "middle_left_slider", x=-12.64, y=-11.73, z=6.76, range=(-36.4, 0))
    upper_middle_slider = slider(sliding_plate, "upper_middle_slider", x=-31.05, y=-29.74, rx=180)
    lower_middle_slider = slider(sliding_plate, "lower_middle_slider", x=-10.31, y=1.62, range=(-29.6, 0))
    middle_right_slider = slider(sliding_plate, "middle_right_slider", x=-1.31, y=-10.72, rx=180)
    lower_right_slider = slider(sliding_plate, "lower_right_slider", x=-29.43, y=-12.14, rx=180)
    upper_right_slider = slider(sliding_plate, "upper_right_slider", x=0.11, y=-28.12, rx=180)
    return s3d.assembly(
        "sliding_plate_mechanism",
        base_plate,
        sliding_plate,
        upper_left_slider,
        lower_left_slider,
        middle_left_slider,
        upper_middle_slider,
        lower_middle_slider,
        middle_right_slider,
        lower_right_slider,
        upper_right_slider,
    )


def plate(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(sliding_plate_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-18, 22))
    return body


def slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(0, 24.5)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(slider_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=range)
    return body


def base_plate_body():
    square_slider_1 = s3d.transform(square_slider("square_slider_1"), x=42.13, y=19.11, z=50.12, rx=0, ry=0, rz=0)
    square_slider_3 = s3d.transform(square_slider("square_slider_3"), x=-30.11, y=-32.45, z=45.04, rx=0, ry=0, rz=0)
    square_slider_4 = s3d.transform(square_slider("square_slider_4"), x=-47.44, y=16.79, z=2.53, rx=0, ry=0, rz=0)
    perforated_plate_2 = s3d.transform(
        perforated_plate("perforated_plate_2"), x=-28.59, y=-3.52, z=41.23, rx=0, ry=0, rz=0
    )
    return s3d.group("base_plate", square_slider_1, square_slider_3, square_slider_4, perforated_plate_2)


def sliding_plate_body(name):
    piece = s3d.transform(perforated_plate(f"{name}_piece"), x=-13.55, y=-15.58, z=-23.28, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def slider_body(name):
    piece = s3d.transform(square_slider(f"{name}_piece"), x=0, y=0, z=2.54, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def square_slider(name):
    return s3d.extrude(name, s3d.rect(8.38, 8.38), 5.08, both=True)


def perforated_plate(name, width=50.8, length=127, thick=12.7, opening=8.8):
    plate = s3d.extrude(name, s3d.rect(width, length, r=4), thick, both=True)
    positions = [(-14, 16), (3, 16), (14, 15), (-16, 3), (0, 3), (14, 4), (-18, -14), (-2, -14), (14, -14), (0, -30)]
    for x, y in positions:
        tool = s3d.extrude("opening", s3d.rect(opening, opening), thick + 2)
        tool = s3d.at(tool, x=x, y=y, z=-thick / 2 - 1)
        s3d.cut(plate, tool)
    return plate
