import sand3d as s3d


def fence_section():
    fixed_post = fixed_post_body()
    sliding_post = post(fixed_post, "sliding_post", x=0.02, y=-797.16, z=307.5, rx=-90)
    return s3d.assembly("fence_section", fixed_post, sliding_post)


def post(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_post = s3d.at(sliding_post_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_post, frame, kind="prismatic", range=(-1799.7, 0))
    return sliding_post


def fixed_post_body():
    fence_rail_40x50_1 = s3d.transform(
        block("fence_rail_40x50_1", 50.03, 1999.54, 40), x=-189.22, y=0.17, z=715.77, ry=90
    )
    fence_rail_50x50_1 = s3d.transform(block("fence_rail_50x50_1", 50.03, 1999.54, 50), x=84.8, y=-2.69, z=466.83)
    hollow_fence_block_2 = s3d.transform(hollow_fence_block("hollow_fence_block_2"), x=0.02, y=-897.38, z=310)
    hollow_fence_block_3 = s3d.transform(hollow_fence_block("hollow_fence_block_3"), x=0.02, y=-899.88, z=510.22, rx=90)
    fence_rail_50x50_2 = s3d.transform(block("fence_rail_50x50_2", 50.03, 1999.54, 50), x=-65.2, y=-2.69, z=466.83)
    hollow_fence_block_5 = s3d.transform(hollow_fence_block("hollow_fence_block_5"), x=0.02, y=-899.88, z=710.66, rx=90)
    fence_rail_50x50_3 = s3d.transform(block("fence_rail_50x50_3", 50.03, 1999.54, 50), x=184.8, y=-2.69, z=466.83)
    fence_rail_40x50_2 = s3d.transform(
        block("fence_rail_40x50_2", 50.03, 1999.54, 40), x=-190.2, y=-2.69, z=466.83, ry=90
    )
    hollow_fence_block_7 = s3d.transform(hollow_fence_block("hollow_fence_block_7"), x=0.02, y=-897.38, z=110)
    fence_rail_50x50_4 = s3d.transform(block("fence_rail_50x50_4", 50.03, 1999.54, 50), x=134.8, y=-2.69, z=466.83)
    fence_rail_50x50_5 = s3d.transform(block("fence_rail_50x50_5", 50.03, 1999.54, 50), x=-15.2, y=-2.69, z=466.83)
    fence_rail_50x50_6 = s3d.transform(block("fence_rail_50x50_6", 50.03, 1999.54, 50), x=34.8, y=-2.69, z=466.83)
    fence_rail_40x50_3 = s3d.transform(
        block("fence_rail_40x50_3", 50.03, 1999.54, 40), x=-150.2, y=-2.69, z=466.83, ry=90
    )
    fence_rail_40x50_4 = s3d.transform(
        block("fence_rail_40x50_4", 50.03, 1999.54, 40), x=-110.2, y=-2.69, z=466.83, ry=90
    )
    fence_rail_40x50_5 = s3d.transform(
        block("fence_rail_40x50_5", 50.03, 1999.54, 40), x=-189.22, y=0.17, z=665.74, ry=90
    )
    return s3d.group(
        "fixed_post",
        fence_rail_40x50_1,
        fence_rail_50x50_1,
        hollow_fence_block_2,
        hollow_fence_block_3,
        fence_rail_50x50_2,
        hollow_fence_block_5,
        fence_rail_50x50_3,
        fence_rail_40x50_2,
        hollow_fence_block_7,
        fence_rail_50x50_4,
        fence_rail_50x50_5,
        fence_rail_50x50_6,
        fence_rail_40x50_3,
        fence_rail_40x50_4,
        fence_rail_40x50_5,
    )


def sliding_post_body(name):
    sliding_post_hollow_fence_block_1 = s3d.transform(
        hollow_fence_block(f"{name}_hollow_fence_block_1"), y=-202.72, z=1696.97, rx=180
    )
    sliding_post_hollow_fence_block_2 = s3d.transform(
        hollow_fence_block(f"{name}_hollow_fence_block_2"), y=197.5, z=1699.47, rx=90
    )
    sliding_post_hollow_fence_block_3 = s3d.transform(
        hollow_fence_block(f"{name}_hollow_fence_block_3"), y=-2.5, z=1699.47, rx=90
    )
    sliding_post_hollow_fence_block_4 = s3d.transform(
        hollow_fence_block(f"{name}_hollow_fence_block_4"), y=-403.16, z=1696.97, rx=180
    )
    return s3d.group(
        name,
        sliding_post_hollow_fence_block_1,
        sliding_post_hollow_fence_block_2,
        sliding_post_hollow_fence_block_3,
        sliding_post_hollow_fence_block_4,
    )


def block(name, sx=50.03, sy=1999.54, sz=40):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def hollow_fence_block(name, length=499.61, depth=200.48, height=200):
    end_wall = 40
    side_wall = 30
    outer = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    opening = s3d.extrude("opening", s3d.rect(length - 2 * end_wall, depth - 2 * side_wall), height + 2, both=True)
    return s3d.cut(outer, opening)
