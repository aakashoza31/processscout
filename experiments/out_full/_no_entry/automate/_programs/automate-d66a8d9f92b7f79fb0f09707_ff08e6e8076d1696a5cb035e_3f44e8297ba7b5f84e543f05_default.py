import sand3d as s3d


def telescoping_guide():
    fixed_guide = fixed_guide_body()
    sliding_guide = guide(fixed_guide, "sliding_guide", y=1.7, z=26.5, rx=90)
    return s3d.assembly("telescoping_guide", fixed_guide, sliding_guide)


def guide(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_guide = s3d.at(sliding_guide_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_guide, frame, kind="prismatic", range=(0, 48.5))
    return sliding_guide


def fixed_guide_body():
    guide_section_2 = s3d.transform(guide_section("guide_section_2"), x=0, y=-24.3, z=25, rx=0, ry=0, rz=0)
    return s3d.group("fixed_guide", guide_section_2)


def sliding_guide_body(name):
    piece = s3d.transform(guide_section(f"{name}_piece"), x=0, y=-1.5, z=-22.5, rx=-90, ry=0, rz=0)
    return s3d.group(name, piece)


def guide_section(name, width=25, length=60, height=50, tongue_half=11.68, clearance=1, socket_back=0.43):
    end_length = length / 4
    body = s3d.at(s3d.cylinder(name, height, length - end_length), rx=90, x=width / 2, y=length / 2)
    limit = s3d.extrude("half_space", s3d.rect(width, length), height, both=True)
    body = s3d.intersect(body, limit)
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(width / 2, end_length), tongue_half * 2, both=True),
        x=width / 4,
        y=-(length - end_length) / 2,
    )
    body = s3d.join(body, tongue)
    return socket(body, width, length, end_length, tongue_half + clearance, socket_back)


def socket(ob, width, length, depth, half_height, back):
    tool = s3d.at(
        s3d.extrude("socket", s3d.rect(width / 2 + back, depth), half_height * 2, both=True),
        x=(width / 2 - back) / 2,
        y=(length - depth) / 2,
    )
    return s3d.cut(ob, tool)
