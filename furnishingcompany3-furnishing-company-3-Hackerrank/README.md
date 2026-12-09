# [Furnishing company 3](https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/furnishing-company-3/problem?isFullScreen=true)
## Medium
<div class="challenge-body-html"><div class="challenge_problem_statement"><div class="msB challenge_problem_statement_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>A furnishing company is manufacturing a new collection of curtains. The curtains are of two colors aqua(a) and black (b). The curtains color is represented as a string(str) consisting of a’s and b’s of length N. Then, they are packed (substring) into L number of curtains in each box. The box with the maximum number of ‘aqua’ (a) color curtains is labeled. The task here is to find the number of ‘aqua’ color curtains in the labeled box.</p>

<p>Note :</p>

<pre><code>       If ‘L’ is not a multiple of N, the remaining number of curtains should be considered as a substring too. In simple words, after dividing the curtain in sets of ‘L’, any curtains left will be another set(refer example 1)
</code></pre></div></div></div><div class="challenge_input_format"><div class="msB challenge_input_format_title"><p><strong>Input Format</strong></p></div><div class="msB challenge_input_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>The input format for testing </p>

<p>The candidate has to write the code to accept two inputs separated by a new line.</p>

<p>First input- Accept string that contains character a and b only</p>

<p>Second input- Accept value for N(Positive integer number)</p>

<p>Example 1:</p>

<p>Input :</p>

<p>bbbaaababa -&gt; Value of str</p>

<p>3    -&gt; Value of L</p>

<p>Output:</p>

<p>3   -&gt; Maximum number of a’s</p>

<p>Explanation:</p>

<p>From the input given above.</p>

<p>Dividing the string into sets of 3 characters each </p>

<p>Set 1: {b,b,b}</p>

<p>Set 2: {a,a,a}</p>

<p>Set 3: {b,a,b}</p>

<p>Set 4: {a} -&gt; leftover characters also as taken as another set</p>

<p>Among all the sets, Set 2 has more number of a’s. The number of a’s in set 2 is 3.</p>

<p>Hence, the output is 3.</p>

<p>Example 2:</p>

<p>Input :</p>

<p>abbbaabbb -&gt; Value of str</p>

<p>5   -&gt; Value of L</p>

<p>Output:</p>

<p>2   -&gt; Maximum number of a’s</p>

<p>Explanation:</p>

<p>From the input given above,</p>

<p>Dividing the string into sets of 5 characters each.</p>

<p>Set 1: {a,b,b,b,b}</p>

<p>Set 2: {a,a,b,b,b}</p>

<p>Among both the sets, set 2 has more number of a’s. The number of a’s in set 2 is 2.</p>

<p>Hence, the output is 2.</p></div></div></div><div class="challenge_constraints"><div class="msB challenge_constraints_title"><p><strong>Constraints</strong></p></div><div class="msB challenge_constraints_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>1&lt;=L&lt;=10</p>

<p>1&lt;=N&lt;=50</p></div></div></div><div class="challenge_output_format"><div class="msB challenge_output_format_title"><p><strong>Output Format</strong></p></div><div class="msB challenge_output_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>The output should be a positive integer number of print the message(if any) given in the problem statement.(Check the output in Example 1, Example 2).</p></div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 0</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">baabaaab</span>
<span class="err">4</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 0</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">The Maximum number of a's is 003...</span>
</pre></div>
</div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 1</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">baaaabbbbaaab</span>
<span class="err">2</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 1</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">The Maximum number of a's is 02...</span>
</pre></div>
</div></div></div></div>