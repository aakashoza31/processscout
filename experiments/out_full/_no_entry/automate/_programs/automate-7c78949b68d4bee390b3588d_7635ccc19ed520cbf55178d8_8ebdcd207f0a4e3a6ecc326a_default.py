import sand3d as s3d


def front_1_assembly():
    front_1 = front_1_body()
    sliding_bar = bar(front_1, "sliding_bar", x=-1000, y=735.96, z=100, rx=90)
    return s3d.assembly("front_1_assembly", front_1, sliding_bar)


def bar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_bar = s3d.at(sliding_bar_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_bar, frame, kind="prismatic", range=(-214, 1736))
    return sliding_bar


def front_1_body():
    frame_bar_1 = s3d.transform(frame_bar("frame_bar_1"), x=0, y=-775, z=50, rx=0, ry=0, rz=0)
    notched_rail_piece = s3d.transform(notched_rail("notched_rail"), x=-875, y=0, z=100, rx=0, ry=0, rz=90)
    return s3d.group("front_1_body", frame_bar_1, notched_rail_piece)


def sliding_bar_body(name):
    piece = s3d.transform(frame_bar(f"{name}_piece"), x=1000, y=-50, z=-25, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def frame_bar(name):
    return s3d.extrude(name, s3d.rect(2000.0, 50.0), 100.0, both=True)


def notched_rail(name, length=2000, depth=50, height=100):
    rail = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    notch = s3d.at(s3d.extrude("notch", s3d.rect(depth, depth), height / 2, both=True), z=-height / 4)
    notches = s3d.at(notch, on=s3d.grid(2, 1, length * 0.775))
    s3d.cut(rail, notches)
    return rail
