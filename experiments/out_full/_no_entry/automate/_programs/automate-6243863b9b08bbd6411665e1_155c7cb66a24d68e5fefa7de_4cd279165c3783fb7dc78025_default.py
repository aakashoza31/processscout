import sand3d as s3d


def six_pin_mounting_plate():
    anchor_pin = anchor_pin_body()
    pin_carrier = carrier(anchor_pin, "pin_carrier", x=-46.95, y=0.05, z=39.03, rx=90)
    upper_right_pin = pin_pattern(pin_carrier, "upper_right_pin", x=93.81, y=54.16, rx=180)
    right_pin = pin_pattern(pin_carrier, "right_pin", x=93.81, rx=180)
    lower_right_pin = pin_pattern(pin_carrier, "lower_right_pin", x=46.9, y=81.24, rx=180)
    lower_left_pin = pin_pattern(pin_carrier, "lower_left_pin", y=54.16, rx=180)
    left_pin = pin_pattern(pin_carrier, "left_pin", x=46.9, y=-27.08, rx=180)
    return s3d.assembly(
        "six_pin_mounting_plate",
        anchor_pin,
        pin_carrier,
        upper_right_pin,
        right_pin,
        lower_right_pin,
        lower_left_pin,
        left_pin,
        pin_carrier=pin_carrier,
        upper_right_pin=upper_right_pin,
        right_pin=right_pin,
        lower_right_pin=lower_right_pin,
        lower_left_pin=lower_left_pin,
        left_pin=left_pin,
    )


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(pin_carrier_body(f"{name}_role"), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def pin_pattern(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    role = s3d.at(pin_body(f"{name}_role"), on=frame)
    s3d.joint(f"{name}_spin", role, frame, kind="continuous")
    return role


def anchor_pin_body():
    piece = dowel_pin("dowel_pin_1")
    piece = s3d.transform(piece, x=-46.95, y=-12.45, z=39.03, rx=0, ry=0, rz=0)
    return s3d.group("anchor_pin", piece)


def pin_carrier_body(name):
    piece = mounting_plate(f"{name}_piece")
    piece = s3d.transform(piece, x=46.9, y=27.08, z=-12.5, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def pin_body(name):
    piece = dowel_pin(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-12.5, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def dowel_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.82), 25.0, both=True), rx=90)


def mounting_plate(name, diameter=132.16, thickness=25, hole_d=8.82, pitch_radius=54.16):
    plate = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), rx=90)
    face_frame = s3d.Frame(normal=(0, 1, 0))
    diagonals = s3d.ring(2, pitch_radius, start=30, angle=120, on=face_frame) + s3d.ring(
        2, pitch_radius, start=210, angle=120, on=face_frame
    )
    s3d.hole(plate, hole_d, on=diagonals)
    ends = [s3d.Frame((0, 0, -pitch_radius), normal=(0, 1, 0)), s3d.Frame((0, 0, pitch_radius), normal=(0, 1, 0))]
    s3d.hole(plate, hole_d, on=ends)
    return plate
