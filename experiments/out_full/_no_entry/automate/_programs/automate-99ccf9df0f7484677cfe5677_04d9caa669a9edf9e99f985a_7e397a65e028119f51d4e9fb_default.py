import sand3d as s3d


def sliding_plunger():
    housing = housing_body()
    plunger_carriage = carriage(housing, "plunger_carriage", x=-0.01, y=-0.02, z=110.97)
    return s3d.assembly("sliding_plunger", housing, plunger_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    plunger = s3d.at(plunger_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", plunger, frame, kind="prismatic", range=(-11.1, 11.1))
    return plunger


def housing_body():
    housing_piece = plunger_housing("housing_plunger_housing")
    washer_piece = guide_washer("housing_guide_washer")
    s3d.transform(housing_piece, x=-0.01, y=-0.02, z=70.77)
    s3d.transform(washer_piece, x=-0.01, y=-0.02, z=96.47)
    return s3d.group("housing", housing_piece, washer_piece)


def plunger_carriage_body(name):
    piece = plunger(f"{name}_piece")
    s3d.transform(piece, z=-55.5)
    return s3d.group(name, piece)


def plunger_housing(name, diameter=40, height=60):
    r_outer = diameter / 2
    r_lower = 35 / 2
    r_bore = 23 / 2
    r_relief = 24.2 / 2
    r_small = 16.1 / 2
    z_shoulder = height / 2 - 5
    z_bore_end = height / 2 + 27.2
    section = [
        (r_small, -29.7),
        (r_lower - 2.5, -30),
        (r_lower, -28),
        (r_lower, -5),
        (r_outer, -4.7),
        (r_outer, 28),
        (r_outer - 2, 30),
        (r_bore + 0.3, 30),
        (r_bore, 29.7),
        (r_bore, 28.5),
        ((r_relief + r_bore) / 2, 28.5),
        ((r_relief + r_bore) / 2, 27.2),
        (r_bore, 27.2),
        (r_bore, -12.8),
        (r_small, -12.8),
        (r_small, -29.7),
    ]
    return s3d.revolve(name, section)


def plunger(name, length=111, body_d=16, flange_d=22.5, bore_d=6.8):
    bottom = -length / 2
    cone_top = bottom + 10
    flange_bottom = 2.5
    flange_top = 5.5
    top = length / 2
    profile = [
        (0, bottom),
        (4.5, bottom),
        (body_d / 2, cone_top),
        (body_d / 2, flange_bottom),
        (flange_d / 2, flange_bottom),
        (flange_d / 2, flange_top),
        (body_d / 2, flange_top),
        (body_d / 2, top),
        (0, top),
    ]
    part = s3d.revolve(name, profile)
    bore_len = 17.15
    bore_start = top - bore_len
    boring = s3d.at(s3d.cylinder("bore tool", bore_d, bore_len), z=bore_start + bore_len / 2)
    part = s3d.cut(part, boring)
    point = s3d.at(s3d.cone("drill point", bore_d, 3.9), z=bore_start - 3.9 / 2)
    return s3d.cut(part, point)


def guide_washer(name):
    ob = s3d.extrude(name, s3d.circle(22.9), 3.0, both=True)
    s3d.hole(ob, 16.1)
    return s3d.at(ob)
