# [Rotate Array 90](https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/rotate-array-90-2/problem?isFullScreen=true)
## Medium
<div class="challenge-body-html"><div class="challenge_problem_statement"><div class="msB challenge_problem_statement_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>A customer support company maintains the weekly shift schedule of its employees in an array. To ensure fair distribution of responsibilities, the schedule is rotated by K positions at the beginning of every week. Employees who reach the end of the schedule continue from the beginning, maintaining the same relative order. Since the company manages thousands of employees across multiple branches, the rotation must be performed efficiently. Your task is to update the shift schedule after rotating it by K positions to the right.</p>

<pre><code>Given an array of integers and an integer K, rotate the array to the right by K positions.

Note: If K is greater than the size of the array, consider K = K % N.
</code></pre></div></div></div><div class="challenge_input_format"><div class="msB challenge_input_format_title"><p><strong>Input Format</strong></p></div><div class="msB challenge_input_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><ul>
<li>The first line contains an integer N, representing the number of elements in the array.</li>
<li>The second line contains N space-separated integers.</li>
<li>The third line contains an integer K, representing the number of positions to rotate.</li>
</ul></div></div></div><div class="challenge_constraints"><div class="msB challenge_constraints_title"><p><strong>Constraints</strong></p></div><div class="msB challenge_constraints_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><ul>
<li>1 ≤ N ≤ 10^5</li>
<li>0 ≤ K ≤ 10^9</li>
<li>-10^9 ≤ A[i] ≤ 10^9</li>
</ul></div></div></div><div class="challenge_output_format"><div class="msB challenge_output_format_title"><p><strong>Output Format</strong></p></div><div class="msB challenge_output_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><ul>
<li>Print the array after rotating it to the right by K positions.</li>
</ul></div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 0</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">4</span>
<span class="err">100 200 300 400</span>
<span class="err">0</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 0</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">100 200 300 400</span>
</pre></div>
</div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 1</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">6</span>
<span class="err">10 20 30 40 50 60</span>
<span class="err">2</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 1</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">50 60 10 20 30 40</span>
</pre></div>
</div></div></div></div>