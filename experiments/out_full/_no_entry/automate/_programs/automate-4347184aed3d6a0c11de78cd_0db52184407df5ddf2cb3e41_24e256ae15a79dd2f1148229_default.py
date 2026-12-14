import sand3d as s3d


def three_link_linkage():
    center_link = center_link_body()
    left_link = link(center_link, "left_link", x=-57.39, y=-0.12, z=20)
    right_link = link(center_link, "right_link", x=61.01, y=0.06, z=10, rx=180, piece_x=57.38, piece_y=0.18)
    return s3d.assembly("three_link_linkage", center_link, left_link, right_link)


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=-61.03, piece_y=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    link_body_part = s3d.at(link_body(name, x=piece_x, y=piece_y), on=frame)
    s3d.joint(f"{name}_spin", link_body_part, frame, kind="continuous")
    return link_body_part


def center_link_body():
    connecting_link_1 = connecting_link("connecting_link_1")
    connecting_link_1 = s3d.transform(connecting_link_1, x=-0.02, y=0.06, z=13.5, rx=0, ry=0, rz=0)
    return s3d.group("center_link", connecting_link_1)


def link_body(name, x=-61.03, y=0):
    piece = connecting_link(f"{name}_piece")
    piece = s3d.transform(piece, x=x, y=y, z=3.5, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def connecting_link(
    name,
    length=134.75,
    width=11.26,
    height=13,
    plate_t=10,
    bore_d=5,
    bore_x=-57.38,
    bore_y=-0.18,
    pin_x=61.03,
):
    pin_length = height - plate_t
    link = s3d.at(s3d.extrude(name, s3d.rect(length, width), plate_t, both=True), z=pin_length / 2)
    drill_link(link, bore_d, bore_x, bore_y)
    pin = s3d.at(s3d.cylinder("locating_pin", bore_d, pin_length), x=pin_x, z=-height / 2)
    return s3d.join(link, pin)


def drill_link(link, diameter, x, y):
    return s3d.hole(link, diameter, on=link.face("top").move(x=x, y=y))
