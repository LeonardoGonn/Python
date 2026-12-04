def minus_line(length, color='none', style='none', background='none', end=True):
    from color import paint
    if end:
        print(paint(style, color, background) + '-' * length, paint())
    else:
        print(paint(style, color, background) + '-' * length)
    return


def minequal_line(length, color='none', style='none', background='none', end=True):
    from color import paint
    if end:
        print(paint(style, color, background) + '-=' * (length // 2), paint())
    else:
        print(paint(style, color, background) + '-=' * (length // 2))

def til_line(length, color='none', style='none', background='none', end=True):
    from color import paint
    if end:
        print(paint(style, color, background) + '~' * length, paint())
    else:
        print(paint(style, color, background) + '~' * length)
