import sand3d as s3d


def freestanding_rail():
    rail_member = rail_member_body()
    left_upright = upright(rail_member, "left_upright", side=-1)
    right_upright = upright(rail_member, "right_upright")
    left = support(left_upright, "left", y=-100)
    right = support(right_upright, "right", y=-100)
    return s3d.assembly("freestanding_rail", rail_member, left_upright, right_upright, left, right)


def upright(parent, name, side=1):
    frame = s3d.local(parent, -10.02, 125.04 * side, 210.04, 90, 0, 0)
    body = s3d.at(upright_post_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def support(parent, stem, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    post = s3d.at(upright_post_body(f"{stem}_post"), on=frame)
    s3d.joint(f"{stem}_post_spin", post, frame, kind="continuous")
    foot_plate_frame = s3d.local(post, 0, -100, 0, 0, 0, 0)
    foot_plate = s3d.at(foot_plate_body(f"{stem}_foot_plate"), on=foot_plate_frame)
    s3d.joint(f"{stem}_foot_plate_spin", foot_plate, foot_plate_frame, kind="continuous")
    return s3d.assembly(stem, post, foot_plate, post=post, foot_plate=foot_plate)


def rail_member_body():
    crossbar_piece = s3d.transform(crossbar("crossbar_piece"), x=-10.02, y=-0.04, z=210.04, rx=0, ry=0, rz=0)
    return s3d.group("rail_member", crossbar_piece)


def upright_post_body(name):
    piece = s3d.transform(upright_post(f"{name}_piece"), x=0, y=-50, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def foot_plate_body(name):
    piece = s3d.transform(base_plate(f"{name}_piece"), x=10, y=-5, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def crossbar(name):
    return s3d.at(s3d.extrude(name, s3d.circle(30.0), 250.0, both=True), rx=90)


def upright_post(name):
    return s3d.at(s3d.extrude(name, s3d.circle(15.0), 100.0, both=True))


def base_plate(name):
    return s3d.extrude(name, s3d.rect(80.0, 60.0), 10.0, both=True)
