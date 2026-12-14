import sand3d as s3d


def telescoping_probe():
    probe_base = probe_base_body()
    middle_tube_carriage = middle_tube_carrier(probe_base, "middle_tube_carriage", x=0.05, y=-12.57, z=1.29, rx=90)
    collar_carriage = collar_holder(probe_base, "collar_carriage", x=0.05, y=-14.49, z=1.29, rx=90)
    outer_tube_carriage = outer_tube_sleeve(probe_base, "outer_tube_carriage", x=0.05, y=162.65, z=1.29, rx=-90)
    probe_rod_carriage = probe_rod_carrier(outer_tube_carriage, "probe_rod_carriage", z=-325.32)
    return s3d.assembly(
        "telescoping_probe", probe_base, middle_tube_carriage, collar_carriage, outer_tube_carriage, probe_rod_carriage
    )


def middle_tube_carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    middle_tube_carriage = s3d.at(middle_tube_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", middle_tube_carriage, frame, kind="prismatic", range=(-7, 7))
    return middle_tube_carriage


def collar_holder(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    collar_carriage = s3d.at(collar_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", collar_carriage, frame, kind="prismatic", range=(0, 38))
    return collar_carriage


def outer_tube_sleeve(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    outer_tube_carriage = s3d.at(outer_tube_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", outer_tube_carriage, frame, kind="prismatic", range=(-137.1, 0))
    return outer_tube_carriage


def probe_rod_carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    probe_rod_carriage = s3d.at(probe_rod_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", probe_rod_carriage, frame, kind="prismatic", range=(0, 225.3))
    return probe_rod_carriage


def probe_base_body():
    guide_tube_piece = s3d.transform(tube("guide_tube", bore=1.98, d=2.15, length=40), x=0.05, y=-34.5, z=1.29)
    return s3d.group("probe_base", guide_tube_piece)


def middle_tube_carriage_body(name):
    piece = s3d.transform(tube(f"{name}_piece", bore=2.25, d=2.44, length=70), x=0, y=0, z=35, rx=90)
    return s3d.group(name, piece)


def collar_carriage_body(name):
    piece = s3d.transform(threaded_collar(f"{name}_piece"), x=0, y=0, z=-0.13, rx=-90)
    return s3d.group(name, piece)


def outer_tube_carriage_body(name):
    piece = s3d.transform(tube(f"{name}_piece", bore=2.45, d=2.51, length=80), x=0, y=0, z=-40, rx=90)
    return s3d.group(name, piece)


def probe_rod_carriage_body(name):
    piece = s3d.transform(tapered_probe_rod(f"{name}_piece"), x=0, y=0, z=50, rx=90)
    return s3d.group(name, piece)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)


def threaded_collar(name, length=4.25, major_d=2.24, shaft_d=2.05, band_length=1.5, band_y=0.62):
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), length, both=True), rx=90)
    band = s3d.at(s3d.extrude(name + "_band", s3d.circle(major_d), band_length, both=True), rx=90, y=band_y)
    s3d.join(shaft, band)
    return shaft


def tapered_probe_rod(name, d=2.2, length=100, taper=0.11):
    rod = s3d.extrude(name, s3d.circle(d), length, taper=taper, both=True)
    return s3d.at(rod, rx=90)
