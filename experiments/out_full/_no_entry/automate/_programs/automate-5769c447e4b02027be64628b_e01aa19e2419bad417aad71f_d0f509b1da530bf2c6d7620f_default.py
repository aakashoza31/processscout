import sand3d as s3d


def rack_and_pinion_jack():
    pinion_gear = pinion_gear_body()
    sliding_crank = crank(pinion_gear, "sliding_crank", x=-47.06, y=-53.11, z=281.08, ry=-30)
    cover_plate_body = cover(pinion_gear, "cover_plate_body", x=-9.77, y=32.61, z=111.16)
    return s3d.assembly("rack_and_pinion_jack", pinion_gear, sliding_crank, cover_plate_body)


def crank(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank_handle = s3d.at(sliding_crank_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", crank_handle, frame, kind="prismatic", range=(-130.5, 0))
    return crank_handle


def cover(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cover_plate = s3d.at(cover_plate_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", cover_plate, frame, kind="prismatic", range=(-127, 19.1))
    return cover_plate


def pinion_gear_body():
    mounting_base_piece = s3d.transform(mounting_base("mounting_base_piece"), x=29.61, y=22.86, z=6.38, rx=180, rz=180)
    pinion_piece = s3d.transform(pinion("pinion_piece"), x=23.55, y=-0.73, z=158.78, ry=60)
    bushing_piece = s3d.transform(bushing("bushing_piece"), x=23.55, y=52.42, z=158.78)
    rack_piece = s3d.transform(rack("rack_piece"), x=2.93, y=23.09, z=111.16)
    return s3d.group("pinion_gear_body", mounting_base_piece, pinion_piece, bushing_piece, rack_piece)


def sliding_crank_body(name):
    sliding_crank_body_piece = s3d.transform(crank_handle(f"{name}_piece"), z=-70.61, ry=90)
    return s3d.group(name, sliding_crank_body_piece)


def cover_plate_body(name):
    cover_plate_body_piece = s3d.transform(cover_plate(f"{name}_piece"), x=-3.12, y=-9.52, z=47.63)
    return s3d.group(name, cover_plate_body_piece)


def mounting_base(
    name,
    diameter=88.9,
    thickness=12.7,
    bore_d=6.35,
    notch_pitch=57.15,
    right_width=20.62,
    left_width=23.8,
    top_width=17.45,
    bottom_width=14.27,
    offset_x=-0.29,
    offset_y=0.22,
):
    import math

    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    plate = notch(plate, diameter / 2, thickness, notch_pitch / 2, right_width, bore_d / 2, 0)
    plate = notch(plate, diameter / 2, thickness, notch_pitch / 2, top_width, bore_d / 2, 90)
    plate = notch(plate, diameter / 2, thickness, notch_pitch / 2, left_width, bore_d / 2, 180)
    plate = notch(plate, diameter / 2, thickness, notch_pitch / 2, bottom_width, bore_d / 2, 270)
    plate = s3d.hole(plate, bore_d)
    return s3d.at(plate, x=offset_x, y=offset_y)


def notch(plate, radius, thickness, pitch, width, fillet_r, angle):
    import math

    half = width / 2
    cy = half + fillet_r
    cx = math.sqrt((radius - fillet_r) ** 2 - cy**2)
    tangent = math.degrees(math.atan2(cy, cx))
    outline = s3d.poly(
        [
            (pitch, -half),
            s3d.arc(center=(pitch, 0), r=half, start=270, end=90),
            (cx, half),
            s3d.arc(center=(cx, cy), r=fillet_r, start=270, end=360 + tangent),
            (radius * 2, radius),
            (radius * 2, -radius),
            s3d.arc(center=(cx, -cy), r=fillet_r, start=-tangent, end=90),
            (pitch, -half),
        ]
    )
    tool = s3d.extrude("open_notch", outline, thickness * 2, both=True)
    tool = s3d.at(tool, rz=angle)
    return s3d.cut(plate, tool)


def pinion(name, body_d=31.75, body_l=46.1, spline_d=17.5, spline_l=55.63, end_d=12.7, end_l=23.88, bore_d=12.7):
    body_y = -40.51
    spline_y = 10.35
    end_y = 51.63
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_l, both=True), rx=-90, y=body_y)
    splines = s3d.at(s3d.extrude("splines", s3d.circle(spline_d), spline_l, both=True), rx=-90, y=spline_y)
    end = s3d.at(s3d.extrude("end_shaft", s3d.circle(end_d), end_l, both=True), rx=-90, y=end_y)
    joiner = s3d.at(s3d.extrude("joiner", s3d.circle(spline_d), 1.53, both=True), rx=-90, y=38.93)
    lower = s3d.at(s3d.cone("lower_chamfer", body_d, 1.53, d2=28.7), rx=-90, y=-65.09)
    upper = s3d.at(s3d.cone("upper_chamfer", end_d, 1.52, d2=9.65), rx=-90, y=63.57)
    part = s3d.join(body, splines, end, joiner, lower, upper)
    s3d.hole(part, bore_d, on=s3d.Frame((0, -52.39, 0), normal=(1, 0, 0), up=(0, 1, 0)))
    return part


def bushing(name, outer_d=19.05, bore_d=12.7, length=25.4, chamfer_d=14.22, outer_chamfer_d=17.53):
    body = s3d.extrude(name, s3d.circle(outer_d), length, both=True, on=s3d.Frame(normal=(0, 1, 0)))
    s3d.hole(body, bore_d, on=s3d.Frame(normal=(0, 1, 0)))
    s3d.hole(body, bore_d, depth=0.76, csk=(chamfer_d, 90), on=s3d.bbox(body, "+Y"))
    s3d.hole(body, bore_d, depth=0.76, csk=(chamfer_d, 90), on=s3d.bbox(body, "-Y"))
    s3d.chamfer(body, 0.76, edges="top bottom")
    return body


def crank_handle(name, length=203.2, grip_d=19.05, shaft_d=12.19, shaft_length=176.28, pitch=190.5, fillet_r=1.52):
    grip_length = length - pitch
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True), x=0.76, ry=90)
    grip = s3d.at(s3d.extrude("grip", s3d.circle(grip_d), grip_length, both=True), x=pitch / 2, ry=90)
    other = s3d.transform(s3d.copy(grip), mirror="x")
    s3d.join(shaft, grip, other)
    return shaft


def rack(name, w=25.4, d=19.05, h=196.85):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    teeth = s3d.at(s3d.extrude("tooth", s3d.rect(w, 1.0), 1.2, both=True), on=s3d.grid(1, 33, 5.0).turn(rx=90))
    s3d.join(body, teeth)
    return body


def cover_plate(
    name,
    thickness=12.7,
    width=44.45,
    height=63.5,
    hole_d=4.76,
    counterbore_d=9.53,
    hole_pitch_y=31.75,
    hole_pitch_z=50.8,
    relief_width=19.05,
    relief_floor=3.12,
):
    plate = s3d.extrude(name, s3d.rect(height, width, r=thickness / 2), thickness, both=True)
    drill_pattern(plate, hole_d, counterbore_d, thickness / 2, hole_pitch_z, hole_pitch_y)
    plate = s3d.transform(plate, ry=90)
    face_relief(plate, height, relief_width, thickness / 2 - relief_floor)
    return plate


def drill_pattern(plate, diameter, counterbore_d, depth, pitch_long, pitch_short):
    s3d.hole(
        plate,
        diameter,
        cbore=(counterbore_d, depth),
        on=s3d.grid(2, 2, pitch_long, pitch_short, on=plate.face("bottom")),
    )


def face_relief(plate, height, width, depth):
    s3d.pocket(plate, s3d.rect(width, height), depth=depth, on=s3d.bbox(plate, "+X"))
