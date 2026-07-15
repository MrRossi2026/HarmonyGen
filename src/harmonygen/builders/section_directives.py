from harmonygen.models.section_type import SectionType

from .section_action import SectionAction
from .section_directive import SectionDirective


SECTION_DIRECTIVES = {
    "soc": SectionDirective(
        SectionAction.START,
        SectionType.CHORUS,
    ),
    "start_of_chorus": SectionDirective(
        SectionAction.START,
        SectionType.CHORUS,
    ),
    "eoc": SectionDirective(
        SectionAction.END,
        SectionType.CHORUS,
    ),
    "end_of_chorus": SectionDirective(
        SectionAction.END,
        SectionType.CHORUS,
    ),

    "sob": SectionDirective(
        SectionAction.START,
        SectionType.BRIDGE,
    ),
    "start_of_bridge": SectionDirective(
        SectionAction.START,
        SectionType.BRIDGE,
    ),
    "eob": SectionDirective(
        SectionAction.END,
        SectionType.BRIDGE,
    ),
    "end_of_bridge": SectionDirective(
        SectionAction.END,
        SectionType.BRIDGE,
    ),

    "sov": SectionDirective(
        SectionAction.START,
        SectionType.VERSE,
    ),
    "start_of_verse": SectionDirective(
        SectionAction.START,
        SectionType.VERSE,
    ),
    "eov": SectionDirective(
        SectionAction.END,
        SectionType.VERSE,
    ),
    "end_of_verse": SectionDirective(
        SectionAction.END,
        SectionType.VERSE,
    ),

    "soi": SectionDirective(
        SectionAction.START,
        SectionType.INTRO,
    ),
    "start_of_intro": SectionDirective(
        SectionAction.START,
        SectionType.INTRO,
    ),
    "eoi": SectionDirective(
        SectionAction.END,
        SectionType.INTRO,
    ),
    "end_of_intro": SectionDirective(
        SectionAction.END,
        SectionType.INTRO,
    ),

    "soo": SectionDirective(
        SectionAction.START,
        SectionType.OUTRO,
    ),
    "start_of_outro": SectionDirective(
        SectionAction.START,
        SectionType.OUTRO,
    ),
    "eoo": SectionDirective(
        SectionAction.END,
        SectionType.OUTRO,
    ),
    "end_of_outro": SectionDirective(
        SectionAction.END,
        SectionType.OUTRO,
    ),

    "sot": SectionDirective(
        SectionAction.START,
        SectionType.TAG,
    ),
    "start_of_tag": SectionDirective(
        SectionAction.START,
        SectionType.TAG,
    ),
    "eot": SectionDirective(
        SectionAction.END,
        SectionType.TAG,
    ),
    "end_of_tag": SectionDirective(
        SectionAction.END,
        SectionType.TAG,
    ),
}