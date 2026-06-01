from jobspy.util import markdown_converter


def test_markdown_converter_adds_blank_line_before_list_after_heading():
    html = (
        "<strong>OUR HIRING PROCESS:<br/><br/></strong>"
        "<ul><li>We will review your application against our job requirements.</li></ul>"
    )

    markdown = markdown_converter(html)

    assert markdown.startswith("**OUR HIRING PROCESS:**")
    assert "\n\n* We will review your application against our job requirements." in markdown
