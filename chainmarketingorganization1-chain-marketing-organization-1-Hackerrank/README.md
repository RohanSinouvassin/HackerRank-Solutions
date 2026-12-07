# [Chain Marketing Organization 1](https://www.hackerrank.com/contests/smvec-cse-02-day-06-string/challenges/chain-marketing-organization-1/problem?isFullScreen=true)
## Medium
<div class="challenge-body-html"><div class="challenge_problem_statement"><div class="msB challenge_problem_statement_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Chain Marketing Organization has has a scheme for income generation, through which its members generate income for themselves. The scheme is such that suppose A joins the scheme and makes R and V to join this scheme  then A is Parent Member of R and V who are child Members. When any member joins the scheme then the parent gets total commission of 10% from each of its child members.
Child members receive commission of 5% respectively. If a Parent member does not have any member joined under him, then he gets commission of 5%.
Take name of the members joining the scheme as input.
Display how many members joined the scheme including parent member.Calculate the Total commission gained by each members in the scheme. The fixed amount for joining the scheme is Rs.5000 on which commission will be generated
SchemeAmount = 5000</p>

<p>Example 1: When there are more than one child members </p>

<p>Input : (Do not give input prompts.Accept values as follows. )</p>

<pre><code> Amit    //Enter parent Member as this
 Y       //Enter Y if  Parent member has child members otherwise enter N
 Rajesh,Virat        //Enter names of child members of Amit in comma separated
</code></pre>

<p>Output:(Final Output must be in format given below.)</p>

<pre><code> TOTAL MEMBERS:3
 COMISSION DETAILS
 Amit: 1000 INR
 Rajesh :250 INR
 Virat: 250 INR
</code></pre>

<p>Example 2: When there is only one child member in the hierarchy
Input :</p>

<pre><code>  Amit
  Y
  Rajesh
</code></pre>

<p>Output:</p>

<pre><code>  Total Members: 2 
  Comission Details
  Amit: 500 INR
  Rajesh: 250 INR
</code></pre></div></div></div><div class="challenge_input_format"><div class="msB challenge_input_format_title"><p><strong>Input Format</strong></p></div><div class="msB challenge_input_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><ol>
<li>Input corresponds to the parents name</li>
<li>Input corresponds to the child members(Y or N)</li>
<li>Input corresponds to the child name separated by comma.</li>
</ol></div></div></div><div class="challenge_constraints"><div class="msB challenge_constraints_title"><p><strong>Constraints</strong></p></div><div class="msB challenge_constraints_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>No Constraints</p></div></div></div><div class="challenge_output_format"><div class="msB challenge_output_format_title"><p><strong>Output Format</strong></p></div><div class="msB challenge_output_format_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><p>Execute the given format output.</p></div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 0</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">Amit</span>
<span class="err">Y</span>
<span class="err">Rajesh,Virat</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 0</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">TOTAL MEMBERS:3</span>
<span class="err">COMISSION DETAILS</span>
<span class="err">Amit: 1000 INR</span>
<span class="err">Rajesh: 250 INR</span>
<span class="err">Virat: 250 INR</span>
</pre></div>
</div></div></div><div class="challenge_sample_input"><div class="msB challenge_sample_input_title"><p><strong>Sample Input 1</strong></p></div><div class="msB challenge_sample_input_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">Amit</span>
<span class="err">N</span>
</pre></div>
</div></div></div><div class="challenge_sample_output"><div class="msB challenge_sample_output_title"><p><strong>Sample Output 1</strong></p></div><div class="msB challenge_sample_output_body"><div class="hackdown-content"><svg style="display: none;"><defs id="MathJax_SVG_glyphs"></defs></svg><div class="highlight"><pre><span></span><span class="err">Total Members: 1 </span>
<span class="err">Comission Details</span>
<span class="err">Amit: 250 INR</span>
</pre></div>
</div></div></div></div>