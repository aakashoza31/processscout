import sand3d as s3d


def telescoping_rod():
    fixed_bushing = fixed_bushing_body()
    sliding_shaft = rod(fixed_bushing, "sliding_shaft", x=0.02, y=87, z=25.59, rx=-90)
    moving_bushing = bushing(sliding_shaft, "moving_bushing", z=-196.74, rx=180)
    sliding_sleeve = sleeve(sliding_shaft, "sliding_sleeve", z=-92.79)
    return s3d.assembly("telescoping_rod", fixed_bushing, sliding_shaft, moving_bushing, sliding_sleeve)


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rod_body = s3d.at(sliding_shaft_body(name), on=frame)
    s3d.joint(f"{name}_slide", rod_body, frame, kind="prismatic", range=(-26.2, 26.2))
    return rod_body


def bushing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bushing_body = s3d.at(moving_bushing_body(name), on=frame)
    s3d.joint(f"{name}_slide", bushing_body, frame, kind="prismatic", range=(-198.5, 21))
    return bushing_body


def sleeve(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sleeve_body = s3d.at(sliding_sleeve_body(name), on=frame)
    s3d.joint(f"{name}_slide", sleeve_body, frame, kind="prismatic", range=(-110.7, 83.3))
    return sleeve_body


def fixed_bushing_body():
    piece = end_bushing("end_bushing_1")
    piece = s3d.transform(piece, x=0.02, y=108, z=25.59)
    return s3d.group("fixed_bushing", piece)


def sliding_shaft_body(name):
    piece = s3d.transform(shaft(f"{name}_piece"), z=-87.04, rx=-90)
    return s3d.group(name, piece)


def moving_bushing_body(name):
    piece = s3d.transform(end_bushing(f"{name}_piece"), z=-21, rx=90)
    return s3d.group(name, piece)


def sliding_sleeve_body(name):
    piece = s3d.transform(guide_sleeve(f"{name}_piece"), z=19.42, rx=90)
    return s3d.group(name, piece)


def end_bushing(name):
    return tube(name, d=50.1, length=42, bore=40.55)


def guide_sleeve(name):
    return tube(name, d=51.1, length=67.5, bore=40.55)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, rx=90)


def shaft(name, length=261.5, shaft_d=40, collar_d=50, collar_l=5.5):
    shoulder_l = collar_d - shaft_d
    main_l = length - collar_l - shoulder_l
    main = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), main_l, both=True), y=5.75, rx=90)
    collar_y = -length / 2 + collar_l / 2
    collar = s3d.at(s3d.extrude("collar", s3d.circle(collar_d), collar_l, both=True), y=collar_y, rx=90)
    shoulder_y = -length / 2 + collar_l
    shoulder = s3d.at(s3d.cone("shoulder", shaft_d, shoulder_l, d2=collar_d), y=shoulder_y, rx=-90)
    return s3d.join(main, collar, shoulder)
