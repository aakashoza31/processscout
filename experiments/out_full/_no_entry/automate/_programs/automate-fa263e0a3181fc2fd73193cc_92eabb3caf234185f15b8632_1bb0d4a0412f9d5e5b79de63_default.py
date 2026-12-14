import sand3d as s3d


def linear_slide():
    rail_base = rail_base_body()
    sliding_carriage = carriage(rail_base, "sliding_carriage", x=-0.4, y=-19.58, z=1.95, rx=90)
    return s3d.assembly("linear_slide", rail_base, sliding_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_plate = s3d.at(sliding_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_plate, frame, kind="prismatic", range=(0, 21.1))
    return sliding_plate


def rail_base_body():
    slide_rail_piece = slide_rail("slide_rail_piece")
    slide_rail_piece = s3d.transform(slide_rail_piece, x=0, y=-9.08, z=1.96, rx=0, ry=0, rz=0)
    return s3d.group("rail_base", slide_rail_piece)


def sliding_carriage_body(name):
    piece = sliding_plate(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-30.1, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def slide_rail(
    name,
    length=100,
    width=25,
    thickness=4,
    corner_radius=2,
    upper_left=-40.8,
    upper_right=40,
    lower_left=-36.13,
    lower_right=34.17,
    upper_back=-10.5,
    lower_back=-8.45,
    ledge_z=-0.98,
    roof_z=0.96,
):
    rail = s3d.extrude(name, s3d.rect(length, width, r=corner_radius), thickness, both=True)
    rail = open_recess(rail, upper_left, upper_right, upper_back, width / 2, ledge_z, roof_z)
    rail = open_recess(rail, lower_left, lower_right, lower_back, width / 2, -thickness / 2, ledge_z)
    return rail


def open_recess(rail, left, right, back, front, bottom, top):
    tool = s3d.extrude("open_recess", s3d.rect(right - left, front - back), top - bottom)
    tool = s3d.at(tool, x=(left + right) / 2, y=(back + front) / 2, z=bottom)
    return s3d.cut(rail, tool)


def sliding_plate(name):
    return s3d.extrude(name, s3d.rect(79.0, 22.0), 1.5, both=True)
