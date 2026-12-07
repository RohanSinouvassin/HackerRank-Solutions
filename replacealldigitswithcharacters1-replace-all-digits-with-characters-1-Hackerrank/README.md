# [Replace All Digits with Characters 1](https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/replace-all-digits-with-characters-1/problem?isFullScreen=true)
## Medium
<div class="challenge-body-html"><div class="challenge_problem_statement"><div class="msB challenge_problem_statement_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>You are given a 0-indexed string s that has lowercase English letters in its even indices and digits in its odd indices.</p>

<p>You must perform an operation shift(c, x), where c is a character and x is a digit, that returns the xth character after c.</p>

<p>For example, shift('a', 5) = 'f' and shift('x', 0) = 'x'.
For every odd index i, you want to replace the digit s[i] with the result of the shift(s[i-1], s[i]) operation.</p>

<p>Return s after replacing all digits. It is guaranteed that shift(s[i-1], s[i]) will never exceed 'z'.</p>

<p>Note that shift(c, x) is not a preloaded function, but an operation to be implemented as part of the solution.</p></div></div></div><div class="challenge_input_format"><div class="msB challenge_input_format_title"><p><strong>Input Format</strong></p></div><div class="msB challenge_input_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Example 1:</p>

<p>Input: s = "a1c1e1"</p>

<p>Output: "abcdef"</p>

<p>Explanation: The digits are replaced as follows:</p>

<ul>
<li>s[1] -&gt; shift('a',1) = 'b'</li>
<li>s[3] -&gt; shift('c',1) = 'd'</li>
<li>s[5] -&gt; shift('e',1) = 'f'
Example 2:</li>
</ul>

<p>Input: s = "a1b2c3d4e"</p>

<p>Output: "abbdcfdhe"</p>

<p>Explanation: The digits are replaced as follows:</p>

<ul>
<li>s[1] -&gt; shift('a',1) = 'b'</li>
<li>s[3] -&gt; shift('b',2) = 'd'</li>
<li>s[5] -&gt; shift('c',3) = 'f'</li>
<li>s[7] -&gt; shift('d',4) = 'h'</li>
</ul></div></div></div><div class="challenge_constraints"><div class="msB challenge_constraints_title"><p><strong>Constraints</strong></p></div><div class="msB challenge_constraints_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Constraints:</p>

<p>1 &lt;= s.length &lt;= 100
s consists only of lowercase English letters and digits.
shift(s[i-1], s[i]) &lt;= 'z' for all odd indices i.</p></div></div></div><div class="challenge_output_format"><div class="msB challenge_output_format_title"><p><strong>Output Format</strong></p></div><div class="msB challenge_output_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Execute the output in given sample input format</p></div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 0</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">a1c1e1</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 0</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">abcdef</span>
</pre></div>
</div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 1</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">a1b2c3d4e</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 1</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">abbdcfdhe</span>
</pre></div>
</div></div></div></div>