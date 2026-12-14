import sand3d as s3d


def track_saw_guide():
    fixed_end = fixed_end_body()
    track_carriage = carriage(fixed_end, "track_carriage", x=0.17, y=-1219.22, z=19.09, rx=-90)
    left = rail_carriage(track_carriage, "left", x=-17.53, y=-0.04, z=1219.2, rx=-90, rz=-90)
    end_block_carriage = sliding_carriage(track_carriage, "end_block_carriage", x=-0.25, z=2438.4, rz=90)
    right = rail_carriage(track_carriage, "right", x=17.39, y=-0.04, z=1219.2, rx=90, rz=-90, support_range=(0, 34.6))
    return s3d.assembly("track_saw_guide", fixed_end, track_carriage, left, end_block_carriage, right)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    track_carriage = s3d.at(track_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", track_carriage, frame, kind="prismatic", range=(-19.1, 0))
    return track_carriage


def rail_carriage(parent, stem, x=0, y=0, z=0, rx=0, ry=0, rz=0, support_range=(0, 35.2)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    support = s3d.at(support_body(f"{stem}_support"), on=frame)
    s3d.joint(f"{stem}_support_slide", support, frame, kind="prismatic", range=support_range)
    rail_frame = s3d.local(support, 0, 0, -88.9, 180, 0, 0)
    rail = s3d.at(rail_body(f"{stem}_rail"), on=rail_frame)
    s3d.joint(f"{stem}_rail_slide", rail, rail_frame, kind="prismatic", range=(-88.9, 0))
    return s3d.assembly(stem, support, rail, support=support, rail=rail)


def sliding_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    block_carriage = s3d.at(end_block_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", block_carriage, frame, kind="prismatic", range=(-2438.4, 0))
    return block_carriage


def fixed_end_body():
    piece = s3d.transform(block("end_block_1", 19.05, 38.1, 250.83), x=0.17, y=-1228.75, z=19.09, rx=90, rz=90)
    return s3d.group("fixed_end", piece)


def track_carriage_body(name):
    piece = s3d.transform(guide_track(f"{name}_piece"), x=0.25, y=-0.04, z=1219.2, rx=90)
    return s3d.group(name, piece)


def support_body(name):
    piece = s3d.transform(block(f"{name}_piece", 19.05, 88.9, 2438.4), z=-44.45, rx=90)
    return s3d.group(name, piece)


def end_block_carriage_body(name):
    piece = s3d.transform(block(f"{name}_piece", 19.05, 38.1, 250.83), z=9.53, ry=90, rz=90)
    return s3d.group(name, piece)


def rail_body(name):
    piece = s3d.transform(block(f"{name}_piece", 19.05, 38.1, 2438.4), z=9.53, ry=90, rz=90)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def guide_track(name, width=34.93, length=2438.4, height=17.46):
    wall = 3.0
    outer = width / 2
    inner = outer - wall
    lip_inner = 9.84
    bottom = -height / 2
    floor = bottom + wall
    top = height / 2
    lip_bottom = top - wall
    profile = s3d.poly(
        [
            (-outer, bottom),
            (outer, bottom),
            (outer, top),
            (lip_inner, top),
            (lip_inner, lip_bottom),
            (inner, lip_bottom),
            (inner, floor),
            (-inner, floor),
            (-inner, lip_bottom),
            (-lip_inner, lip_bottom),
            (-lip_inner, top),
            (-outer, top),
        ]
    )
    track = s3d.extrude(name, profile, length, both=True)
    return s3d.at(track, rx=90)
