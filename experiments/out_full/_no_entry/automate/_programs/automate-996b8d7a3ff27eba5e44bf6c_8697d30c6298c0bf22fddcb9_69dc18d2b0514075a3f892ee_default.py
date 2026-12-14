import sand3d as s3d


def sliding_mount():
    shaft_support = shaft_support_body()
    sliding_plate = carriage(shaft_support, "sliding_plate", x=-18.76, y=0.05, z=63.88, ry=-90)
    return s3d.assembly("sliding_mount", shaft_support, sliding_plate)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_plate = s3d.at(sliding_plate_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_plate, frame, kind="prismatic", range=(-12.5, 0))
    return sliding_plate


def shaft_support_body():
    guide_shaft_piece = s3d.transform(guide_shaft("shaft_support_piece"), x=1.24, y=0.05, z=63.88)
    return s3d.group("shaft_support", guide_shaft_piece)


def sliding_plate_body(name):
    piece = s3d.transform(mounting_plate(f"{name}_piece"), z=-12.5, ry=90)
    return s3d.group(name, piece)


def guide_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(25.04), 40.0, both=True), ry=90)


def mounting_plate(name, x=30, y=184.04, z=127.66, t=2.5):
    outer = s3d.at(s3d.box(name, x, y, z), z=-z / 2)
    cavity = s3d.at(s3d.box("cavity", x - t, y - 2 * t, z - 2 * t), x=t / 2, z=t - z / 2)
    s3d.cut(outer, cavity)
    return outer
