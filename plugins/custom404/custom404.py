"""Render a custom 404 page at the root of the generated site."""

import os

from nikola.plugin_categories import Task


class Custom404(Task):
    """Generate output/404.html from templates/404.tmpl."""

    name = "custom404"

    def gen_tasks(self):
        yield self.group_task()
        output = os.path.join(self.site.config["OUTPUT_FOLDER"], "404.html")
        task = self.site.generic_renderer(
            self.site.config["DEFAULT_LANG"],
            output,
            "404.tmpl",
            self.site.config["FILTERS"],
            context={"title": "Page not found", "permalink": "/404.html"},
            url_type="full_path",
        )
        task["basename"] = self.name
        yield task
