import sand3d as s3d


def crank_linkage():
    input_link = input_link_body()
    bearing_carrier = crank_support(input_link, "bearing_carrier", x=0.05, y=-12.49, z=38.06, rx=90)
    output_link = crank_arm(bearing_carrier, "output_link", z=-25, rz=90)
    return s3d.assembly("crank_linkage", input_link, bearing_carrier, output_link)


def crank_support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bearing_carrier = s3d.at(bearing_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", bearing_carrier, frame, kind="continuous")
    return bearing_carrier


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    output_link = s3d.at(output_link_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", output_link, frame, kind="continuous")
    return output_link


def input_link_body():
    link_plate_1 = s3d.transform(link_plate("link_plate_1"), x=0.05, y=-9.99, z=48.66, ry=-90, rz=90)
    return s3d.group("input_link", link_plate_1)


def bearing_carrier_body(name):
    bearing_carrier_piece = s3d.transform(bearing_bracket(f"{name}_piece"), y=-16.81, z=-12.5, rx=-90, rz=90)
    return s3d.group(name, bearing_carrier_piece)


def output_link_body(name):
    output_link_piece = s3d.transform(link_plate(f"{name}_piece"), x=10.59, z=2.5)
    return s3d.group(name, output_link_piece)


def link_plate(name, length=30, width=10, thickness=5, bore_d=6):
    plate = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(plate, bore_d, on=[(-10.59, 0, 0), (10.86, 0, 0)])
    return plate


def bearing_bracket(
    name,
    w=42.5,
    d=31,
    h=52,
    bore_d=25,
    wall=3,
    cap=2,
    bore_x=-3.75,
    shoulder=6.81,
    nose_half=3.5,
    window_top=18.5,
    window_knee=9.5,
    window_back=1.71,
    hole_d=6,
    hole_x=16.81,
):
    outline = s3d.poly(
        [
            (-w / 2, -h / 2),
            (shoulder, -h / 2),
            (w / 2, -nose_half),
            (w / 2, nose_half),
            (shoulder, h / 2),
            (-w / 2, h / 2),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    body = bearing_opening(body, w, d, h, bore_d, bore_x, wall, cap)
    body = side_windows(body, d, wall, window_back, shoulder, bore_d / 2, window_top, window_knee)
    s3d.hole(body, hole_d, on=s3d.Frame((hole_x, -d / 2, 0), normal=(0, -1, 0)))
    return body


def bearing_opening(body, w, d, h, diameter, x, wall, cap):
    s3d.hole(body, diameter, on=s3d.Frame((x, 0, h / 2 - cap)), depth=h - 2 * cap)
    length = w / 2 - x
    tool = s3d.at(s3d.extrude("opening", s3d.rect(length, d - 2 * wall), h - 2 * cap, both=True), x=x + length / 2)
    return s3d.cut(body, tool)


def side_windows(body, d, wall, back, shoulder, front, top, knee):
    profile = s3d.poly([(back, -top), (shoulder, -top), (front, -knee), (front, knee), (shoulder, top), (back, top)])
    tool = s3d.at(s3d.extrude("window", profile, d, both=True), rx=90)
    return s3d.cut(body, tool)
