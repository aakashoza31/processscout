import sand3d as s3d


def rotary_table():
    spindle_support = spindle_support_body()
    rotating_plate = turntable(spindle_support, "rotating_plate", x=-0.03, y=-0.05, z=18.03)
    return s3d.assembly("rotary_table", spindle_support, rotating_plate)


def turntable(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_plate = s3d.at(rotating_plate_body(name), on=frame)
    s3d.joint(f"{name}_spin", rotating_plate, frame, kind="continuous")
    return rotating_plate


def spindle_support_body():
    piece = s3d.transform(flanged_bushing("spindle_support_piece"), x=-0.03, y=-0.05, z=10.03, rx=180, ry=0, rz=0)
    return s3d.group("spindle_support", piece)


def rotating_plate_body(name):
    piece = s3d.transform(rotary_plate(f"{name}_piece"), x=0, y=0, z=-5, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def flanged_bushing(name, flange_d=25, flange_t=2, shaft_d=15, shaft_l=18, bore_d=5):
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_t, both=True), z=-9)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True), z=1)
    body = s3d.join(flange, shaft)
    s3d.hole(body, bore_d)
    return body


def rotary_plate(name):
    ob = s3d.extrude(name, s3d.circle(100.0), 10.0, both=True)
    s3d.hole(ob, 10.0)
    return s3d.at(ob)
