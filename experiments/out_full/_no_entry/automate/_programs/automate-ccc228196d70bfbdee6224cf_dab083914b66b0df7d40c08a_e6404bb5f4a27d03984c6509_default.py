import sand3d as s3d


def storage_enclosure():
    fixed_base = fixed_base_body()
    cover_carriage = carriage(fixed_base, "cover_carriage", x=43.6, y=2.7, z=82.85)
    return s3d.assembly("storage_enclosure", fixed_base, cover_carriage, cover_carriage=cover_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cover_carriage = s3d.at(cover_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", cover_carriage, frame, kind="prismatic", range=(-82.9, 0))
    return cover_carriage


def fixed_base_body():
    enclosure_base_piece = s3d.transform(enclosure_base("fixed_base_enclosure_base"), x=-1.47, y=2.59, z=19.5)
    inner_block_piece = s3d.transform(inner_block("fixed_base_inner_block"), x=-42.83, y=-7.67, z=17)
    return s3d.group("fixed_base", enclosure_base_piece, inner_block_piece)


def cover_carriage_body(name):
    cover_knob_piece = s3d.transform(cover_knob(f"{name}_cover_knob"), x=-42.05, z=26)
    sliding_cover_piece = s3d.transform(sliding_cover(f"{name}_sliding_cover"), x=-42.05, z=8, rx=180)
    return s3d.group(name, cover_knob_piece, sliding_cover_piece)


def enclosure_base(name, w=169, d=99, h=39, corner_r=5, end_wall=9, side_wall=4.5, web=18, passage=25, floor=3):
    body = s3d.extrude(name, s3d.rect(w, d, r=corner_r), h, both=True)
    cavity_width = (w - 2 * end_wall - web) / 2
    cavity_pitch = cavity_width + web
    hollow_bays(body, cavity_width, d - 2 * side_wall, corner_r, h - floor, cavity_pitch, h / 2)
    open_passage(body, web, passage, h - floor, h / 2)
    return body


def hollow_bays(body, width, depth, radius, height, pitch, top):
    tool = s3d.extrude("bay", s3d.rect(width, depth, r=radius), height)
    tool = s3d.at(tool, on=s3d.grid(2, 1, pitch), z=top - height)
    s3d.cut(body, tool)


def open_passage(body, width, depth, height, top):
    tool = s3d.at(s3d.extrude("passage", s3d.rect(width + 2, depth), height), z=top - height)
    s3d.cut(body, tool)


def cover_knob(name, bottom_d=10, top_d=24.4, height=20):
    body = s3d.at(s3d.cone(name, bottom_d, height, d2=top_d), z=-height / 2)
    s3d.fillet(body, 3, edges="top")
    return body


def inner_block(name):
    return s3d.extrude(name, s3d.rect(64.0, 89.0), 28.0, both=True)


def sliding_cover(
    name, width=169, depth=99, height=16, base_t=3, end_margin=9.4, side_margin=4.7, gap=18, corner=4, bevel=5
):
    base = s3d.at(s3d.extrude(name, s3d.rect(width, depth, r=base_t), base_t), z=-height / 2)
    pad_w = (width - gap) / 2 - end_margin
    pad_d = depth - 2 * side_margin
    pad = raised_pad(pad_w, pad_d, height - base_t, corner, bevel)
    pad = s3d.at(pad, x=-(gap + pad_w) / 2, z=base_t - height / 2)
    twin = s3d.transform(s3d.copy(pad), mirror="x")
    return s3d.join(base, pad, twin)


def raised_pad(width, depth, height, corner, bevel):
    pad = s3d.extrude("pad", s3d.rect(width, depth, r=corner), height)
    return s3d.chamfer(pad, bevel, edges="top")
