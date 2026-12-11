# [Reverse Array in Groups 8](https://www.hackerrank.com/contests/smvec-cse-02-day-07-arrays/challenges/reverse-array-in-groups-8-1/problem?isFullScreen=true)
## Medium
<div class="challenge-body-html"><div class="challenge_problem_statement"><div class="msB challenge_problem_statement_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>A warehouse maintains a list of product IDs in the order they are received for storage. During a quality audit, inspectors review products in fixed-size batches of K items. To simplify the inspection process, the products within each batch must be processed in reverse order while keeping the batches in their original sequence. If the last batch contains fewer than K products, it should also be reversed. Design an efficient program to rearrange the product IDs according to the auditing requirement.</p>

<pre><code>Problem Statement

Given an array of integers and an integer K, reverse the elements of the array in groups of size K. If the last group contains fewer than K elements, reverse that group as well.
</code></pre></div></div></div><div class="challenge_input_format"><div class="msB challenge_input_format_title"><p><strong>Input Format</strong></p></div><div class="msB challenge_input_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>The first line contains an integer N, representing the number of elements in the array.
The second line contains N space-separated integers.
The third line contains an integer K, representing the group size.</p></div></div></div><div class="challenge_constraints"><div class="msB challenge_constraints_title"><p><strong>Constraints</strong></p></div><div class="msB challenge_constraints_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><ul>
<li>1 ≤ N ≤ 10^5</li>
<li>1 ≤ K ≤ N</li>
<li>10^9 ≤ A[i] ≤ 10^9</li>
</ul></div></div></div><div class="challenge_output_format"><div class="msB challenge_output_format_title"><p><strong>Output Format</strong></p></div><div class="msB challenge_output_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Print the array after reversing every group of K elements.</p></div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 0</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">6</span>
<span class="err">11 22 33 44 55 66</span>
<span class="err">1</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 0</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">11 22 33 44 55 66</span>
</pre></div>
</div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 1</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">9</span>
<span class="err">100 200 300 400 500 600 700 800 900</span>
<span class="err">6</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 1</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">600 500 400 300 200 100 900 800 700</span>
</pre></div>
</div></div></div></div>