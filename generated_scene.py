from manim import *

class GeneratedScene(Scene):
    def construct(self):
        # Build a segment tree
        data = [1, 3, 2, 5, 4, 6]
        n = len(data)
        tree = [0] * (4 * n)

        def build(v, tl, tr):
            if tl == tr:
                tree[v] = data[tl]
            else:
                tm = (tl + tr) // 2
                build(2 * v, tl, tm)
                build(2 * v + 1, tm + 1, tr)
                tree[v] = tree[2 * v] + tree[2 * v + 1]

        build(1, 0, n - 1)

        # Visual representation of the segment tree
        tree_nodes = {}
        tree_viz = VGroup()

        def add_node(v, tl, tr, x, y, parent_node=None):
            node_text = Text(f"{tree[v]}").scale(0.5)
            node_circle = Circle(radius=0.3).set_stroke(width=1)
            node_group = VGroup(node_circle, node_text).move_to([x, y, 0])
            tree_nodes[v] = node_group
            tree_viz.add(node_group)
            if parent_node:
                line = Line(parent_node.get_center(), node_group.get_center(), stroke_width=1)
                tree_viz.add(line)

            if tl != tr:
                tm = (tl + tr) // 2
                add_node(2 * v, tl, tm, x - (8 / (2**(y/1.5))), y - 1, node_group)
                add_node(2 * v + 1, tm + 1, tr, x + (8 / (2**(y/1.5))), y - 1, node_group)

        add_node(1, 0, n - 1, 0, 3)

        self.play(Create(tree_viz))
        self.wait(1)

        # Query the segment tree
        def query(v, tl, tr, l, r):
            if l > r:
                return 0
            if l == tl and r == tr:
                return tree[v]
            tm = (tl + tr) // 2
            return query(2 * v, tl, tm, l, min(r, tm)) + \
                   query(2 * v + 1, tm + 1, tr, max(l, tm + 1), r)

        # Example query: sum from index 1 to 4
        query_l, query_r = 1, 4
        result = query(1, 0, n - 1, query_l, query_r)

        # Highlight query range and path
        query_text = Text(f"Query range: [{query_l}, {query_r}]", font_size=24).to_corner(UL)
        result_text = Text(f"Result: {result}", font_size=24).next_to(query_text, DOWN, aligned_edge=LEFT)

        self.play(Write(query_text))
        self.wait(0.5)

        def highlight_query(v, tl, tr, l, r):
            node_group = tree_nodes[v]
            node_circle = node_group[0]
            if r < tl or l > tr:
                return

            if l <= tl and tr <= r:
                self.play(Indicate(node_circle, color=YELLOW))
                return

            tm = (tl + tr) // 2
            self.play(Indicate(node_circle, color=BLUE))
            highlight_query(2 * v, tl, tm, l, r)
            highlight_query(2 * v + 1, tm + 1, tr, l, r)

        highlight_query(1, 0, n - 1, query_l, query_r)
        self.play(Write(result_text))
        self.wait(1)