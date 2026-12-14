import sand3d as s3d


def elevator_lift():
    elevator_carriage = elevator_carriage_body()
    moving_housing = sliding_housing(elevator_carriage, "moving_housing", x=-114.25, z=1066.84)
    return s3d.assembly("elevator_lift", elevator_carriage, moving_housing)


def sliding_housing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    housing = s3d.at(moving_housing_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", housing, frame, kind="prismatic", range=(0, 736.6))
    return housing


def elevator_carriage_body():
    elevator_piece = s3d.transform(elevator("elevator_carriage_piece"), x=-76.15, y=0, z=1282.74, rz=90)
    return s3d.group("elevator_carriage", elevator_piece)


def moving_housing_body(name):
    housing_piece = s3d.transform(housing(f"{name}_piece"), x=114.3, y=0, z=-533.4, rz=90)
    return s3d.group(name, housing_piece)


def elevator(name):
    return s3d.extrude(name, s3d.rect(323.85, 50.8), 1041.4, both=True)


def housing(name, w=431.8, d=228.6, h=1066.8, bore_d=28.57, draft_offset=76.2, bore_y=12.7, recess_pitch=254):
    outline = s3d.poly([(-d / 2, -h / 2), (d / 2, -h / 2), (d / 2, h / 2), (-d / 2 + draft_offset, h / 2)])
    body = s3d.at(s3d.extrude(name, outline, w, both=True), rx=90, rz=90)
    drill_cross_bore(body, bore_d, bore_y, h / 2 - draft_offset, w)
    bottom_recesses(body, draft_offset, recess_pitch, d, h)
    return body


def drill_cross_bore(body, diameter, y, z, length):
    return s3d.hole(body, diameter, on=s3d.Frame((-length / 2, y, z), normal=(-1, 0, 0)))


def bottom_recesses(body, diameter, pitch, depth, height):
    tool = s3d.at(s3d.sphere("spherical recess", diameter), z=-diameter / 2)
    tools = s3d.at(tool, on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, -depth / 2, -height / 2))))
    return s3d.cut(body, tools)
