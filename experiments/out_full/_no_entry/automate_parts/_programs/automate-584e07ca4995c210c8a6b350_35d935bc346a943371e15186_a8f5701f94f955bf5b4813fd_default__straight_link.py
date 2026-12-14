import math

import sand3d as s3d


def straight_link_alone():
    b0 = straight_link_body()
    return s3d.assembly("straight_link_alone", b0)


def straight_link_body():
    return s3d.group(
        "straight_link_body",
        s3d.transform(straight_link("straight_link"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def straight_link(name, length=300, width=34, thickness=12):
    end_length = length / 10
    main_length = length - end_length
    end_width = width * 12 / 17
    main_thickness = thickness / 2
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(width, main_length), main_thickness), y=end_length / 2, z=-6
    )
    end = s3d.at(
        s3d.extrude("narrow_end", s3d.rect(end_width, end_length), thickness),
        y=-main_length / 2,
        z=-6,
    )
    s3d.join(plate, end)
    groove_width = 2
    groove_depth = main_thickness / 3
    groove_length = main_length / 2
    groove = s3d.at(
        s3d.extrude("groove", s3d.rect(groove_width, groove_length), groove_depth),
        y=0,
        z=-6 + main_thickness - groove_depth,
    )
    grooves = s3d.at(s3d.copy(groove), x=width / 5)
    s3d.cut(plate, groove, grooves)
    s3d.hole(plate, 3, on=s3d.local(plate, 0, -136.51, 0, ry=90), depth=10)
    return plate
