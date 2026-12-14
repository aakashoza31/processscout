import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=36.19, rx=0, ry=0, rz=0),
    )


def support_bracket(name, width=25.4, depth=60.59, height=72.37):
    contour = s3d.spline(
        [
            (height * (82 - 224) / 425 * 0.957, depth * (46 - 230) / 356 * 0.953),
            (height * (141 - 224) / 425 * 0.957, depth * (105 - 230) / 356 * 0.953),
            (height * (148 - 224) / 425 * 0.957, depth * (126 - 230) / 356 * 0.953),
            (height * (137 - 224) / 425 * 0.957, depth * (150 - 230) / 356 * 0.953),
            (height * (112 - 224) / 425 * 0.957, depth * (170 - 230) / 356 * 0.953),
            (height * (44 - 224) / 425 * 0.957, depth * (210 - 230) / 356 * 0.953),
            (height * (12 - 224) / 425 * 0.957, depth * (230 - 230) / 356 * 0.953),
            (height * (103 - 224) / 425 * 0.957, depth * (267 - 230) / 356 * 0.953),
            (height * (141 - 224) / 425 * 0.957, depth * (289 - 230) / 356 * 0.953),
            (height * (165 - 224) / 425 * 0.957, depth * (320 - 230) / 356 * 0.953),
            (height * (193 - 224) / 425 * 0.957, depth * (397 - 230) / 356 * 0.953),
            (height * (202 - 224) / 425 * 0.957, depth * (402 - 230) / 356 * 0.953),
            (height * (225 - 224) / 425 * 0.957, depth * (382 - 230) / 356 * 0.953),
            (height * (332 - 224) / 425 * 0.957, depth * (289 - 230) / 356 * 0.953),
            (height * (420 - 224) / 425 * 0.957, depth * (245 - 230) / 356 * 0.953),
            (height * (437 - 224) / 425 * 0.957, depth * (228 - 230) / 356 * 0.953),
            (height * (423 - 224) / 425 * 0.957, depth * (211 - 230) / 356 * 0.953),
            (height * (360 - 224) / 425 * 0.957, depth * (167 - 230) / 356 * 0.953),
            (height * (325 - 224) / 425 * 0.957, depth * (135 - 230) / 356 * 0.953),
            (height * (313 - 224) / 425 * 0.957, depth * (104 - 230) / 356 * 0.953),
            (height * (307 - 224) / 425 * 0.957, depth * (59 - 230) / 356 * 0.953),
            (height * (302 - 224) / 425 * 0.957, depth * (52 - 230) / 356 * 0.953),
            (height * (264 - 224) / 425 * 0.957, depth * (72 - 230) / 356 * 0.953),
            (height * (224 - 224) / 425 * 0.957, depth * (81 - 230) / 356 * 0.953),
            (height * (174 - 224) / 425 * 0.957, depth * (75 - 230) / 356 * 0.953),
        ],
        closed=True,
    )
    body = s3d.extrude(name, contour, width, both=True)
    return s3d.at(body, ry=90, y=1.25)
