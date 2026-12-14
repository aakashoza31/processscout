import sand3d as s3d


def folding_platform():
    center_panel = center_panel_body()
    narrow_leaf = side_leaf(center_panel, "narrow_leaf", x=0.03, y=110.5, z=9.53, rx=-90)
    outer_panel = platform_extension(center_panel, "outer_panel", x=0.03, y=-27.41, z=9.53, rx=-90)
    return s3d.assembly("folding_platform", center_panel, narrow_leaf, outer_panel)


def side_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    narrow_leaf = s3d.at(narrow_leaf_body(name), on=frame)
    s3d.joint(f"{name}_spin", narrow_leaf, frame, kind="continuous")
    return narrow_leaf


def platform_extension(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    outer_panel = s3d.at(outer_panel_body(name), on=frame)
    s3d.joint(f"{name}_spin", outer_panel, frame, kind="continuous")
    return outer_panel


def center_panel_body():
    piece = hole_panel("center_panel_piece")
    piece = s3d.transform(piece, x=0.03, y=41.55, z=9.53, rx=0, ry=0, rz=0)
    return s3d.group("center_panel", piece)


def narrow_leaf_body(name):
    piece = block(f"{name}_piece", 399.62, 53.74, 19)
    piece = s3d.transform(piece, x=0, y=0, z=26.87, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def outer_panel_body(name):
    piece = block(f"{name}_piece", 399.62, 136.89, 19)
    piece = s3d.transform(piece, x=0, y=0, z=-68.44, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def hole_panel(name, w=400.13, d=137.9, t=19, bore_d=30.67):
    panel = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(panel, bore_d, on=(-179.1, 48.23))
    return panel


def block(name, sx=399.62, sy=53.74, sz=19):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
