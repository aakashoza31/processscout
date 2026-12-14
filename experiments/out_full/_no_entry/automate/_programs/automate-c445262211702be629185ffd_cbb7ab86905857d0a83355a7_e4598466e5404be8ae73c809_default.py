import math
import sand3d as s3d


def spool_mechanism():
    housing = housing_body()
    access_cover = cover(housing, "access_cover", x=-25.27, y=-24.31, z=13.95, ry=-90)
    input_spool = spool(housing, "input_spool", x=-0.02, y=1.01, z=25.45, rx=180)
    center_rotor = rotor(input_spool, "center_rotor", z=7.3, rz=19.43)
    output_spool = spool(center_rotor, "output_spool", z=7.3, rz=-19.43)
    return s3d.assembly("spool_mechanism", housing, access_cover, input_spool, center_rotor, output_spool)


def cover(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lid = s3d.at(access_cover_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", lid, frame, kind="prismatic", range=(-0.1, 0.1))
    return lid


def spool(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    side_spool = s3d.at(spool_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", side_spool, frame, kind="continuous")
    return side_spool


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    center_spool = s3d.at(center_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", center_spool, frame, kind="continuous")
    return center_spool


def housing_body():
    holder_piece = holder("holder_piece")
    holder_piece = s3d.transform(holder_piece, x=-0.02, y=-0.24, z=14)
    return s3d.group("housing", holder_piece)


def access_cover_body(name):
    lid_piece = lid(f"{name}_piece")
    lid_piece = s3d.transform(lid_piece, x=0.05, y=-2.5, z=-25.25, ry=90)
    return s3d.group(name, lid_piece)


def spool_body(name):
    side_spool_piece = side_spool(f"{name}_piece")
    side_spool_piece = s3d.transform(side_spool_piece, z=3.65)
    return s3d.group(name, side_spool_piece)


def center_rotor_body(name):
    center_spool_piece = center_spool(f"{name}_piece")
    center_spool_piece = s3d.transform(center_spool_piece, z=3.65)
    return s3d.group(name, center_spool_piece)


def holder(
    name,
    w=50.6,
    d=53.1,
    h=28,
    bore=43,
    recess=45.5,
    roof=2.5,
    mid_h=8.3,
    window_h=15,
    window_d=35,
    axis_y=1.25,
):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    saddle(body, bore, h - 2 * roof, axis_y, d)
    saddle(body, recess, mid_h, axis_y, d)
    window = s3d.at(
        s3d.extrude("side opening", s3d.rect(w / 2, window_d), window_h, both=True),
        x=-w / 4,
        y=axis_y - (bore / 2 - window_d / 2),
    )
    return s3d.cut(body, window)


def saddle(body, diameter, height, axis_y, depth):
    radius = diameter / 2
    profile = s3d.poly(
        [
            (radius, -depth / 2),
            (radius, axis_y),
            s3d.arc(center=(0, axis_y), r=radius, start=0, end=180),
            (-radius, -depth / 2),
        ]
    )
    tool = s3d.extrude("saddle", profile, height, both=True)
    return s3d.cut(body, tool)


def center_spool(name, diameter=44.5, height=21.3, shaft_d=14.35, shaft_length=7, bore_d=12.55, flange_h=7.3):
    flange = s3d.extrude(name, s3d.circle(diameter), flange_h, both=True)
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True)
    upper = s3d.at(s3d.copy(shaft), z=flange_h / 2 + shaft_length / 2)
    lower = s3d.at(shaft, z=-flange_h / 2 - shaft_length / 2)
    s3d.join(flange, upper, lower)
    s3d.hole(flange, bore_d)
    return flange


def side_spool(name):
    ob = s3d.extrude(name, s3d.circle(42.0), 7.3, both=True)
    s3d.hole(ob, 14.35)
    return s3d.at(ob)


def lid(
    name,
    width=50.5,
    depth=5,
    height=27.9,
    radius=2.175,
    rebate_y=0.07,
    lip_y=1.25,
    root_z=11.45,
    upper_lip=12.2,
    lower_lip=12.31,
):
    outline = lid_section(depth, height, radius, rebate_y, lip_y, root_z, upper_lip, lower_lip)
    part = s3d.extrude(name, outline, width, both=True)
    return s3d.at(part, rx=90, rz=90)


def lid_section(depth, height, radius, rebate_y, lip_y, root_z, upper_lip, lower_lip):
    back = -depth / 2
    crown = height / 2
    cy = back + radius
    cz = crown - radius
    return s3d.poly(
        [
            (back, -cz),
            (back, cz),
            s3d.arc(center=(cy, cz), r=radius, start=180, end=90),
            (rebate_y, crown),
            (rebate_y, root_z),
            (lip_y, root_z),
            (lip_y, upper_lip),
            (depth / 2, upper_lip),
            (depth / 2, -lower_lip),
            (lip_y, -lower_lip),
            (lip_y, -root_z),
            (rebate_y, -root_z),
            (rebate_y, -crown),
            (cy, -crown),
            s3d.arc(center=(cy, -cz), r=radius, start=270, end=180),
        ]
    )
