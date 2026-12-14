import sand3d as s3d


def fidget_spinner():
    fixed_support = fixed_support_body()
    rotating_plate = spinner(fixed_support, "rotating_plate", x=-52.3, y=-17.5, z=40, rx=-90, ry=1.96, rz=90)
    return s3d.assembly("fidget_spinner", fixed_support, rotating_plate)


def spinner(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_plate = s3d.at(rotating_plate_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_plate, frame, kind="continuous")
    return rotating_plate


def fixed_support_body():
    bearing_1 = s3d.transform(bearing("bearing_1"), x=15.37, y=18.1, z=35.44)
    bottom_cap_1 = s3d.transform(bottom_cap("bottom_cap_1"), x=15.37, y=18.1, z=29.94)
    top_cap_1 = s3d.transform(top_cap("top_cap_1"), x=-46.8, y=-17.5, z=40, ry=90)
    bearing_2 = s3d.transform(bearing("bearing_2"), x=-48.3, y=-17.5, z=40, ry=90)
    top_cap_2 = s3d.transform(top_cap("top_cap_2"), x=15.37, y=18.1, z=36.94)
    spinner_plate_2 = s3d.transform(spinner_plate("spinner_plate_2"), x=15.74, y=18.75, z=35.44)
    bottom_cap_2 = s3d.transform(bottom_cap("bottom_cap_2"), x=-53.8, y=-17.5, z=40, ry=-90, rz=180)
    return s3d.group(
        "fixed_support", bearing_1, bottom_cap_1, top_cap_1, bearing_2, top_cap_2, spinner_plate_2, bottom_cap_2
    )


def rotating_plate_body(name):
    rotating_plate_piece = s3d.transform(spinner_plate(f"{name}_piece"), x=0.37, y=-0.65, z=-4, rx=180)
    return s3d.group(name, rotating_plate_piece)


def bearing(name):
    ob = s3d.extrude(name, s3d.circle(22.0), 8.0, both=True)
    s3d.hole(ob, 8.0)
    return s3d.at(ob)


def spinner_plate(name, diameter=80, t=8, bore=22, pitch=26.97, cx=-0.37, cy=-0.65):
    plate = s3d.extrude(name, s3d.circle(diameter), t, both=True)
    cut_notches(plate, diameter, t)
    s3d.hole(plate, bore, on=s3d.ring(3, pitch, start=90))
    s3d.hole(plate, bore)
    return s3d.at(plate, x=cx, y=cy)


def cut_notches(plate, diameter, t):
    profile = s3d.poly(
        [
            (13.5, 38),
            (14, 11),
            s3d.arc(through=(16, 3), to=(24, 0)),
            s3d.arc(through=(33, 3), to=(38.6, 10.4)),
            (diameter, 10.4),
            (diameter, diameter),
            (13.5, diameter),
        ]
    )
    tool = s3d.extrude("notch", profile, t * 2, both=True)
    s3d.cut(plate, s3d.at(tool, on=s3d.ring(3, 0)))


def bottom_cap(name, d=18, bore_d=5, height=3):
    bevel_h = height - 1
    rim_h = height - bevel_h
    skirt = s3d.at(s3d.cone("skirt", d - 4, bevel_h, d2=d), z=-height / 2)
    rim = s3d.at(s3d.cylinder("rim", d, rim_h), z=height / 2 - rim_h)
    part = s3d.join(skirt, rim)
    s3d.hole(part, bore_d)
    return part


def top_cap(name, width=18, height=11, bore_d=4.5, stem_d=8, flange_d=18):
    stem = s3d.at(s3d.cylinder("stem", stem_d, 8), z=-height / 2)
    flange = s3d.at(s3d.cylinder("flange", flange_d, 1), z=height / 2 - 3)
    taper = s3d.at(s3d.cone("taper", flange_d, 2, d2=14), z=height / 2 - 2)
    cap = s3d.join(stem, flange, taper)
    s3d.hole(cap, bore_d)
    return cap
