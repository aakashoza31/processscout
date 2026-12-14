import sand3d as s3d


def roller_guide():
    housing = housing_body()
    roller = sliding_spinning_roller(housing, "roller", x=33.48, y=-0.03, z=17.52, ry=-90)
    return s3d.assembly("roller_guide", housing, roller)


def sliding_spinning_roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    roller = s3d.at(roller_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", roller, frame, kind="prismatic", range=(-3.7, 3.3))
    s3d.joint(f"{name}_spin", roller, frame, kind="continuous")
    return roller


def housing_body():
    roller_housing_piece = roller_housing("housing_piece")
    roller_housing_piece = s3d.transform(roller_housing_piece, x=-0.02, y=-0.03, z=17.52)
    return s3d.group("housing", roller_housing_piece)


def roller_body(name):
    hollow_roller_piece = hollow_roller(f"{name}_piece")
    hollow_roller_piece = s3d.transform(hollow_roller_piece, x=0, y=0, z=33.68, ry=90)
    return s3d.group(name, hollow_roller_piece)


def roller_housing(
    name, w=67, d=33, h=35, t=1, hole_d=8, hole_pitch=52, slot_width=10, tooth_pitch=3, tooth_depth=1.5, bore_z=0.25
):
    housing = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    housing = s3d.shell(housing, t, open="top")
    housing = bottom_slot(housing, w - 4 * t, slot_width, t, h, tooth_pitch, tooth_depth)
    housing = side_bores(housing, hole_d, hole_pitch, d, t, bore_z)
    return housing


def bottom_slot(ob, length, width, t, height, pitch, depth):
    frame = s3d.Frame((0, 0, -height / 2), normal=(0, 0, 1))
    tool = s3d.at(s3d.extrude("slot", s3d.rect(length, width), t), on=frame)
    ob = s3d.cut(ob, tool)
    tooth = s3d.extrude("tooth", s3d.poly([(-pitch / 2, 0), (pitch / 2, 0), (0, -depth)]), t)
    teeth = s3d.at(tooth, on=s3d.grid(round(length / pitch), 1, pitch), y=width / 2, z=-height / 2)
    return s3d.join(ob, teeth)


def side_bores(ob, diameter, pitch, depth, wall, z):
    frame = s3d.Frame((0, -depth / 2, z), normal=(0, -1, 0))
    return s3d.hole(ob, diameter, depth=wall, on=s3d.grid(2, 1, pitch, on=frame))


def hollow_roller(name):
    ob = s3d.extrude(name, s3d.circle(30.0), 60.0, both=True)
    s3d.hole(ob, 8.0)
    return s3d.at(ob, ry=90)
