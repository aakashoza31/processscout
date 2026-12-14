import math

import sand3d as s3d


def clamp_half_alone():
    b0 = clamp_half_body()
    return s3d.assembly("clamp_half_alone", b0)


def clamp_half_body():
    return s3d.group(
        "clamp_half_body",
        s3d.transform(clamp_half("clamp_half"), x=0, y=0, z=16.73, rx=0, ry=0, rz=0),
    )


def clamp_half(
    name,
    w=76.25,
    d=38.12,
    h=33.3,
    axis_y=-19.33,
    plate_top=-1.82,
    plate_bottom=-8.17,
    web_top=16.65,
    web_half=4.65,
    slope_foot=9.2,
    blend=5.08,
    lower_radius=22.86,
    lower_top=-12.28,
    bore=9.53,
    bore_pitch=17.78,
    bore_y=-1.55,
    bore_z=9.39,
    heel_width=58.42,
    heel_d=12.31,
    heel_diameter=70.61,
    screw_d=5.33,
    screw_pitch=15.24,
    screw_depth=13.5,
    mouth=7.62,
    center_z=-4.99,
):
    base = s3d.at(s3d.cylinder(name, w, plate_top - plate_bottom), y=axis_y, z=plate_bottom)
    slope = (slope_foot - web_half) / (web_top - plate_top)
    theta = math.degrees(math.atan(slope))
    root = slope_foot + blend * (math.sqrt(1 + slope * slope) - slope)
    outline = s3d.poly(
        [
            (-root, plate_top),
            (root, plate_top),
            s3d.arc(center=(root, plate_top + blend), r=blend, start=270, end=180 + theta),
            (web_half, web_top),
            (-web_half, web_top),
            s3d.arc(center=(-root, plate_top + blend), r=blend, start=360 - theta, end=270),
        ]
    )
    rib = s3d.at(s3d.extrude("web", outline, d * 2, both=True), rx=90)
    base = s3d.join(base, rib)
    base = s3d.intersect(base, s3d.at(s3d.cylinder("round boundary", w, h * 2), y=axis_y, z=-h))
    base = s3d.intersect(
        base, s3d.at(s3d.box("half space", w * 2, d, h * 2), y=axis_y + d / 2, z=-h)
    )
    pad = s3d.at(
        s3d.cylinder("lower pad", lower_radius * 2, plate_bottom - lower_top), y=axis_y, z=lower_top
    )
    pad = s3d.intersect(pad, s3d.at(s3d.box("pad half", w, d, h), y=axis_y + d / 2, z=-h / 2))
    ledge = s3d.at(
        s3d.box("front ledge", heel_width, heel_d, plate_bottom - lower_top),
        y=axis_y + heel_d / 2,
        z=lower_top,
    )
    shoe = s3d.at(s3d.cylinder("heel", heel_diameter, lower_top + h / 2), y=axis_y, z=-h / 2)
    shoe = s3d.intersect(
        shoe, s3d.at(s3d.box("heel limit", w, heel_d, h), y=axis_y + heel_d / 2, z=-h / 2)
    )
    base = s3d.join(base, pad, ledge, shoe)
    base = web_holes(base, bore, bore_pitch, bore_y, bore_z, w)
    base = front_drills(
        base, screw_d, screw_pitch, screw_depth, mouth, axis_y, plate_bottom, center_z
    )
    return base


def web_holes(ob, diameter, pitch, y, z, width):
    frame = s3d.Frame((width / 2, y, z), (1, 0, 0), up=(0, 0, 1))
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=frame))


def front_drills(ob, diameter, pitch, depth, mouth, y, z, center_z):
    frame = s3d.Frame((0, y, z), (0, -1, 0), up=(0, 0, 1))
    s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch * 2, on=frame), depth=depth, csk=(mouth, 90))
    return s3d.hole(
        ob, diameter, on=s3d.Frame((0, y, center_z), (0, -1, 0)), depth=depth, csk=(mouth, 90)
    )
