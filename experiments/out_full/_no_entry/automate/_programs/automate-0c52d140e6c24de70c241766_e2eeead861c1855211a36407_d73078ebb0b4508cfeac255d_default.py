import sand3d as s3d


def masonry_service_chamber():
    fixed_chamber = fixed_chamber_body()
    hinged_hatch = hatch(fixed_chamber, "hinged_hatch", x=186, y=610, z=2232, ry=-90)
    return s3d.assembly("masonry_service_chamber", fixed_chamber, hinged_hatch)


def hatch(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinged_hatch = s3d.at(hinged_hatch_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinged_hatch, frame, kind="continuous")
    return hinged_hatch


def fixed_chamber_body():
    attic_support_batten = s3d.transform(
        block("fixed_chamber_attic_support_batten", 40.95, 922.05, 40), x=-298.48, y=183.83, z=2212
    )
    hinge_support_batten = s3d.transform(
        block("fixed_chamber_hinge_support_batten", 918.01, 40, 40), x=186, y=630, z=2212
    )
    masonry_chamber_shell = s3d.transform(masonry_chamber_shell_part("fixed_chamber_masonry_chamber_shell"), z=1125)
    boiler_support_batten = s3d.transform(
        block("fixed_chamber_boiler_support_batten", 40.95, 923.04, 40), x=629.48, y=143.44, z=2212
    )
    ironing_support_batten = s3d.transform(
        block("fixed_chamber_ironing_support_batten", 918.05, 40.95, 40), x=144.22, y=-302.48, z=2212
    )
    return s3d.group(
        "fixed_chamber",
        attic_support_batten,
        hinge_support_batten,
        masonry_chamber_shell,
        boiler_support_batten,
        ironing_support_batten,
    )


def hinged_hatch_body(name):
    piece = s3d.transform(inspection_hatch(f"{name}_piece"), x=9, y=-464, z=20, ry=90)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def masonry_chamber_shell_part(
    name,
    width=1500,
    depth=1500,
    height=2250,
    wall_x=100.5,
    wall_y=100,
    collar_height=250,
    return_x=431.5,
    return_y=427.5,
    jog=49.78,
):
    left, right = -width / 2, width / 2
    front, back = -depth / 2, depth / 2
    inner_x = right - wall_x
    inner_y = back - wall_y
    shoulder_x = left + return_x
    outline = s3d.poly(
        [
            (left, inner_y - jog),
            (shoulder_x, inner_y - jog),
            (shoulder_x, inner_y),
            (inner_x, inner_y),
            (inner_x, front),
            (right, front),
            (right, back),
            (left, back),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, height - collar_height), z=-height / 2)
    collar = make_collar(width, depth, collar_height, shoulder_x, inner_x, front + return_y, inner_y)
    collar = s3d.at(collar, z=height / 2 - collar_height)
    return s3d.join(body, collar)


def make_collar(width, depth, thickness, left, right, front, back):
    collar = s3d.extrude("collar", s3d.rect(width, depth), thickness)
    return s3d.pocket(
        collar,
        s3d.rect(right - left, back - front),
        depth=thickness,
        on=collar.face("top").move(x=(left + right) / 2, y=(front + back) / 2),
    )


def inspection_hatch(name, sx=956.99, sy=928, sz=18):
    return block(name, sx, sy, sz)
