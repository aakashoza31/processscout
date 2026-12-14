import sand3d as s3d


def folding_linkage():
    center_link = center_link_body()
    left_link = link_arm(center_link, "left_link", x=-74.01, y=10.98, z=4.95)
    right_link = link_arm(center_link, "right_link", x=2.91, y=32.95, z=9.95, rz=117.49, piece_rz=-90)
    return s3d.assembly("folding_linkage", center_link, left_link, right_link)


def link_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_rz=90):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    link = s3d.at(link_body(name, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", link, frame, kind="continuous")
    return link


def center_link_body():
    link_bar_1 = s3d.transform(link_bar("center_link_piece"), x=-35.55, y=21.97, z=9.95, rz=15.94)
    return s3d.group("center_link", link_bar_1)


def link_body(name, rz=90):
    piece = s3d.transform(link_bar(f"{name}_piece"), x=0, y=-40, z=0, rz=rz)
    return s3d.group(name, piece)


def link_bar(name, length=100, width=10, height=10, feature_d=5, feature_length=5, offset=40):
    half = height / 2
    bar = s3d.extrude(name, s3d.rect(length, width), half, both=False)
    s3d.hole(bar, feature_d, on=s3d.local(bar, x=offset, z=half))
    shaft = s3d.at(s3d.cylinder("shaft", feature_d, feature_length), x=-offset, z=-feature_length)
    s3d.join(bar, shaft)
    return bar
