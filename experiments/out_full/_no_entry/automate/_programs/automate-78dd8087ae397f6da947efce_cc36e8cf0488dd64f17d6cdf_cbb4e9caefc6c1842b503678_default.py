import math
import sand3d as s3d


def folding_table():
    top = top_body()
    left_folding_leg = braced_leg(top, "left_folding_leg", x=4359.98, y=-590.55, z=246.73, rx=90)
    right_folding_leg = spinning_leg(top, "right_folding_leg", x=-4359.98, y=590.55, z=246.73, rx=-90)
    left_telescoping_leg = extension_leg(left_folding_leg, "left_telescoping_leg", x=26.75, y=-221.56, z=-19.05, rz=90)
    right_telescoping_leg = extension_leg(
        right_folding_leg, "right_telescoping_leg", x=-26.75, y=221.56, z=-19.05, rz=-90
    )
    return s3d.assembly(
        "folding_table", top, left_folding_leg, right_folding_leg, left_telescoping_leg, right_telescoping_leg
    )


def braced_leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(left_folding_leg_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return s3d.assembly(name, body, folding_leg=body, brace_rod=body)


def spinning_leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(right_folding_leg_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return s3d.assembly(name, body, brace_rod=body, folding_leg=body)


def extension_leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent.folding_leg, x, y, z, rx, ry, rz)
    body = s3d.at(telescoping_leg_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(0, 552.5))
    return body


def top_body():
    pieces = []
    pieces.append(s3d.transform(tabletop("tabletop_1"), x=-3797.4, y=304.8, z=186.54, rz=180))
    pieces.append(s3d.transform(perforated_rail("perforated_rail_1"), x=4394.57, y=-304.8, z=258.52))
    pieces.append(s3d.transform(side_rail("side_rail_1"), x=-3805.31, y=9.53, z=146.66, rz=180))
    pieces.append(s3d.transform(front_apron("front_apron_1"), x=3209.92, y=-304.8, z=35.96))
    pieces.append(s3d.transform(perforated_rail("perforated_rail_2"), x=-4394.57, y=304.8, z=258.52, rz=180))
    pieces.append(s3d.transform(side_rail("side_rail_2"), x=-3805.31, y=600.08, z=146.66, rz=180))
    pieces.append(s3d.transform(side_rail("side_rail_3"), x=3805.31, y=-9.52, z=146.66))
    pieces.append(s3d.transform(tabletop("tabletop_2"), x=3797.4, y=-304.8, z=186.54))
    pieces.append(s3d.transform(side_rail("side_rail_4"), x=3805.31, y=-600.07, z=146.66))
    pieces.append(s3d.transform(front_apron("front_apron_2"), x=-3209.92, y=304.8, z=35.96, rz=180))
    return s3d.group("top_body", *pieces)


def left_folding_leg_body(name):
    leg = s3d.transform(folding_leg(f"{name}_folding_leg"), x=8.97, y=-109.68, z=-9.53, rx=-90, rz=90)
    rod = s3d.transform(brace_rod(f"{name}_brace_rod"), x=26.75, y=-221.56, z=-285.75, rx=90)
    return s3d.group(name, leg, rod)


def right_folding_leg_body(name):
    rod = s3d.transform(brace_rod(f"{name}_brace_rod"), x=-26.75, y=221.56, z=-285.75, rx=90)
    leg = s3d.transform(folding_leg(f"{name}_folding_leg"), x=-8.97, y=109.68, z=-9.53, rx=-90, rz=-90)
    return s3d.group(name, rod, leg)


def telescoping_leg_body(name):
    piece = s3d.transform(folding_leg(f"{name}_piece"), x=111.89, y=17.78, z=-542.93, rx=-90)
    return s3d.group(name, piece)


def tabletop(name, w=1201.15, d=609.6, h=247.31):
    t = 19.05
    angle = 11.6
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    plate = s3d.at(plate, ry=-angle)
    bore = s3d.cylinder("bore", 152.4, t)
    bore = s3d.at(bore, x=374.24, z=71.44, ry=-11)
    s3d.cut(plate, bore)
    return plate


def perforated_rail(name, width=30.62, length=609.6, height=65.95, thickness=19.05, bore_d=9.53, pitch=25.4, tilt=10.8):
    span = length - pitch * 1.5
    rise = pitch
    web_height = (height - thickness * math.sin(math.radians(tilt))) / math.cos(math.radians(tilt))
    outline = s3d.poly(
        [
            (-length / 2, 0),
            (-span / 2, 0),
            s3d.arc(through=(0, rise), to=(span / 2, 0)),
            (length / 2, 0),
            (length / 2, web_height),
            (-length / 2, web_height),
        ]
    )
    rail = s3d.extrude(name, outline, thickness, both=True)
    rail = s3d.at(rail, rx=90, rz=90)
    rail = s3d.transform(rail, z=-web_height / 2)
    rail = drill_rows(rail, thickness, pitch, bore_d, web_height)
    return s3d.transform(rail, ry=-tilt)


def drill_rows(rail, thickness, pitch, bore_d, web_height):
    side = s3d.Frame((thickness / 2, 0, pitch * 1.5 - web_height / 2), normal=(1, 0, 0), up=(0, 0, 1))
    return s3d.hole(rail, bore_d, on=s3d.grid(21, 2, pitch, pitch / 2, on=side))


def side_rail(
    name,
    length=1171.72,
    thickness=19.05,
    height=282.52,
    bore_d=31.75,
    end_height=63.5,
    end_inset=11.2,
    foot=25.4,
    quarter_low=-51,
    middle=9,
    quarter_high=52,
    bore_setback=31.19,
    bore_drop=41.19,
):
    half = length / 2
    low = -height / 2
    high = height / 2
    underside = s3d.spline(
        [
            (half, high - end_height),
            (length / 4, quarter_high),
            (0, middle),
            (-length / 4, quarter_low),
            (-half + foot, low),
        ]
    )
    outline = s3d.poly(
        [
            (-half, low),
            (-half, low + end_height),
            (half - end_inset, high),
            (half, high - end_height),
            underside,
            (-half, low),
        ]
    )
    rail = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    return rail_bore(rail, bore_d, half - bore_setback, high - bore_drop, thickness)


def rail_bore(rail, diameter, x, z, thickness):
    return s3d.hole(rail, diameter, on=s3d.Frame((x, -thickness / 2, z), normal=(0, -1, 0)))


def front_apron(name, width=19.05, length=609.6, height=61.12):
    half = length / 2
    top = [(-half, 0), (half, 0)]
    bottom = [
        (-half, -height),
        (-half * 0.65, -height * 0.66),
        (0, -height * 0.55),
        (half * 0.65, -height * 0.66),
        (half, -height),
    ]
    return s3d.at(s3d.body(name, [(-half, width), (half, width)], top, bottom), z=height / 2)


def folding_leg(
    name,
    length=274.21,
    thickness=19.05,
    height=82.03,
    end_radius=19.05,
    crown_x=82.86,
    crown_z=21.97,
    nose_x=116.93,
    nose_z=11.58,
    lower_x=118.05,
    lower_z=5.68,
    heel_x=115.83,
    heel_z=2.4,
    large_x=-111.89,
    large_z=-17.78,
    small_x=109.68,
    small_z=8.97,
):
    outline = s3d.poly(
        [
            (-length / 2, -height / 2),
            (-length / 2, 0),
            s3d.arc(center=(crown_x, crown_z), r=end_radius, start=100, end=70),
            s3d.arc(center=(nose_x, nose_z), r=end_radius, start=70, end=0),
            s3d.arc(center=(lower_x, lower_z), r=end_radius, start=0, end=-60),
            s3d.arc(center=(heel_x, heel_z), r=end_radius, start=-60, end=-80),
            (crown_x, -height / 2 + thickness),
            (-length / 2, -height / 2),
        ]
    )
    leg = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    leg = leg_bore(leg, thickness, large_x, large_z, thickness)
    return leg_bore(leg, thickness / 3, small_x, small_z, thickness)


def leg_bore(ob, diameter, x, z, thickness):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, -thickness / 2, z), normal=(0, -1, 0)))


def brace_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(19.05), 571.5, both=True), rx=90)
