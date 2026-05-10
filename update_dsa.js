const fs = require('fs');
const path = require('path');

const dataFile = path.join(__dirname, 'src', 'data', 'roadmap-data.json');
const data = JSON.parse(fs.readFileSync(dataFile, 'utf8'));

const dsaAnswers = {
  "dsa-39": `A **Red-Black Tree** is a kind of self-balancing binary search tree where each node has an extra bit, and that bit is often interpreted as the color (red or black) of the node.

### Properties
1. Every node is either red or black.
2. The root is always black.
3. Every leaf (NIL) is black.
4. If a node is red, then both its children are black.
5. For each node, all simple paths from the node to descendant leaves contain the same number of black nodes.

### Visual Representation
\`\`\`mermaid
graph TD
    Node1((20)) --> Node2((10))
    Node1 --> Node3((30))
    Node2 --> Node4((5))
    Node2 --> Node5((15))
    
    style Node1 fill:#000,color:#fff,stroke:#fff
    style Node2 fill:#f00,color:#fff,stroke:#333
    style Node3 fill:#000,color:#fff,stroke:#fff
    style Node4 fill:#000,color:#fff,stroke:#fff
    style Node5 fill:#000,color:#fff,stroke:#fff
\`\`\`

### Comparison with AVL Tree
- **AVL trees** are more rigidly balanced and hence provide faster lookups.
- **Red-Black trees** provide faster insertion and deletion as they require fewer rotations.

### Use Cases
- Implementation of \`std::map\` in C++.
- Completely Fair Scheduler in Linux.`,

  "dsa-58": `**Interpolation Search** is an improved variant of binary search for instances where the values in a sorted array are uniformly distributed.

### How It Works
- It calculates the probable position of the target element based on the formula:
  \`pos = low + [ (x - arr[low]) * (high - low) / (arr[high] - arr[low]) ]\`

### Visual Representation
\`\`\`mermaid
graph LR
    subgraph Array
    A[10] --- B[20] --- C[30] --- D[40] --- E[50] --- F[60] --- G[70]
    end
    Target((Target: 40)) -.->|Formula points to| D
    style D fill:#f9f,stroke:#333,stroke-width:2px
\`\`\`

### Comparison with Binary Search
- Binary search always goes to the middle element.
- Interpolation search may go to different locations according to the value of the key being searched.

### Time Complexity
- **Average**: O(log log N)
- **Worst**: O(N) (when data is not uniformly distributed).`,

  "dsa-60": `**Exponential Search** involves two steps to find an element in a sorted array:
1. Find a range in which the element resides (using exponential increments: 1, 2, 4, 8...).
2. Perform a binary search within that range.

### Visual Representation
\`\`\`mermaid
graph TD
    A[Start: i=1] -->|i = i*2| B[i=2]
    B -->|i = i*2| C[i=4]
    C -->|i = i*2| D[i=8]
    D -->|Element found between 4 and 8| E[Binary Search in range 4 to 8]
    style E fill:#bbf,stroke:#333,stroke-width:2px
\`\`\`

### Use Cases
- Very useful for **unbounded** or **infinite** lists where the size of the array is unknown.
- Works better than binary search when the element is close to the beginning of the array.

### Time Complexity
- **O(log I)** where I is the index of the element being searched.`,

  "dsa-63": `**Strassen's Algorithm** is a divide-and-conquer algorithm for matrix multiplication. It is faster than the standard matrix multiplication algorithm and is useful in practice for large matrices.

### Standard vs Strassen
- **Standard**: Takes 8 multiplications for 2x2 matrices. Complexity: O(N^3).
- **Strassen**: Uses a clever mathematical trick to reduce the number of multiplications to 7 for 2x2 matrices. Complexity: **O(N^2.8074)**.

### Visual Representation
\`\`\`mermaid
graph TD
    Matrix[Matrix A * Matrix B] --> Divide[Divide into 4 sub-matrices each]
    Divide --> Multiplications[Compute 7 multiplications instead of 8]
    Multiplications --> Combine[Combine results to get final matrix]
    style Multiplications fill:#f9f,stroke:#333,stroke-width:2px
\`\`\`

### Approach
It divides matrices into 4 sub-matrices of size N/2 x N/2 and recursively computes the product using 7 multiplications and several additions/subtractions.`,

  "dsa-65": `The **LCS** problem is to find the longest subsequence common to all sequences in a set of sequences (often just two). A subsequence is a sequence that appears in the same relative order, but not necessarily contiguous.

### Approach
- **DP State**: \`dp[i][j]\` is the length of LCS of \`X[0..i-1]\` and \`Y[0..j-1]\`.
- **Transition**:
  - If \`X[i-1] == Y[j-1]\`: \`dp[i][j] = 1 + dp[i-1][j-1]\`
  - Else: \`dp[i][j] = max(dp[i-1][j], dp[i][j-1])\`

### Visual Representation (DP Table)
\`\`\`mermaid
graph TD
    subgraph DP Table
    A["dp[i-1][j-1]"] -->|If Match| B["dp[i][j] = dp[i-1][j-1] + 1"]
    C["dp[i-1][j]"] -->|Else| D["dp[i][j] = max(...)"]
    E["dp[i][j-1]"] -->|Else| D
    end
    style B fill:#bfb,stroke:#333
    style D fill:#fbb,stroke:#333
\`\`\`

### Time Complexity
- **O(N * M)** where N and M are lengths of the strings.`,

  "dsa-67": `**Edit Distance** is a way of quantifying how dissimilar two strings are to one another by counting the minimum number of operations required to transform one string into the other.

### Allowed Operations
1. Insertion of a character.
2. Deletion of a character.
3. Substitution of a character.

### Visual Representation
\`\`\`mermaid
graph TD
    A[String 1: CAT] -->|Operations| B[String 2: CAR]
    B --> C[Match: C -> C]
    B --> D[Match: A -> A]
    B --> E[Replace: T -> R]
    style E fill:#ffb,stroke:#333
\`\`\`

### Approach
- **DP**: \`dp[i][j]\` stores the edit distance between prefixes of length \`i\` and \`j\`.
- If characters match, no operation needed. Else, take \`1 + min\` of insert, delete, or substitute operations.

### Time Complexity
- **O(N * M)**`,

  "dsa-70": `Given a string and a dictionary of words, determine if the string can be segmented into a space-separated sequence of one or more dictionary words.

### Approach
- **DP**: \`dp[i]\` is true if string up to index \`i\` can be segmented.
- We check all prefixes \`j < i\` and if \`dp[j]\` is true and substring \`j\` to \`i\` is in the dictionary, then \`dp[i]\` becomes true.

### Visual Representation
\`\`\`mermaid
graph LR
    String["leetcode"] --> Split1["leet"]
    String --> Split2["code"]
    Split1 -->|In Dict?| Yes1[Yes]
    Split2 -->|In Dict?| Yes2[Yes]
    Yes1 & Yes2 --> Valid[Valid Segmentation]
    style Valid fill:#bfb,stroke:#333
\`\`\`

### Time Complexity
- **O(N^2)** where N is the length of the string.`,

  "dsa-77": `This is a direct application of finding a Minimum Spanning Tree (MST). Given a list of points on a 2D plane, find the minimum cost to connect all points such that there is exactly one path between any two points.

### Cost Function
- Often defined as the **Manhattan distance** between points: \`|x1 - x2| + |y1 - y2|\`.

### Visual Representation
\`\`\`mermaid
graph TD
    A((A)) ---|Cost: 4| B((B))
    A ---|Cost: 2| C((C))
    B ---|Cost: 5| C
    B ---|Cost: 1| D((D))
    C ---|Cost: 8| D
    
    subgraph MST
    A1((A)) ---|2| C1((C))
    A1 ---|4| B1((B))
    B1 ---|1| D1((D))
    end
    
    style A1 fill:#bfb
    style B1 fill:#bfb
    style C1 fill:#bfb
    style D1 fill:#bfb
\`\`\`

### Approach
- Can use Kruskal's or Prim's algorithm. Since every point can connect to every other point, the graph is dense (E = V^2), making Prim's algorithm with a min-heap or simple array a good choice.

### Time Complexity
- **O(V^2)** using Prim's without heap, or **O(E log V)** with heap.`,

  "dsa-79": `**A* Search** is a graph traversal and path search algorithm, which is often used in computer science due to its completeness, optimality, and optimal efficiency.

### Formula
- It uses a best-first search and finds a least-cost path from a given initial node to one goal node.
- It calculates \`f(n) = g(n) + h(n)\`:
  - \`g(n)\`: Actual cost from start to node \`n\`.
  - \`h(n)\`: Heuristic estimate of cost from \`n\` to goal.

### Visual Representation
\`\`\`mermaid
graph LR
    Start((Start)) -->|g=1, h=5| A((A: f=6))
    Start -->|g=2, h=3| B((B: f=5))
    B -->|g=4, h=0| Goal((Goal: f=4))
    style B fill:#bfb
    style Goal fill:#bfb
\`\`\`

### Key Property
- The heuristic must be **admissible** (never overestimates the cost) to guarantee an optimal solution.

### Use Cases
- Pathfinding in video games.
- AI navigation.`,

  "dsa-80": `**Branch and Bound (B&B)** is an algorithm design paradigm which is generally used for solving combinatorial optimization problems. These problems are typically exponential in terms of time complexity and may require exploring all possible permutations in the worst case.

### How It Works
- **Branching**: Dividing the problem into subproblems.
- **Bounding**: Calculating a bound on the best solution possible in a subproblem.
- If the bound is worse than the current best solution, we can **prune** that branch (discard it).

### Visual Representation
\`\`\`mermaid
graph TD
    Root[Root: Bound=10] --> A[Node A: Bound=12]
    Root --> B[Node B: Bound=15]
    A --> C[Node C: Bound=14]
    A --> D[Node D: Bound=18]
    B -->|Pruned| E[Node E: Bound=20]
    style E fill:#faa,stroke:#333
\`\`\`

### Comparison with Backtracking
- Backtracking uses DFS and doesn't use bounds to prune (usually).
- B&B uses BFS or Best-First Search and uses bounds to prune early.

### Use Cases
- Solving TSP.
- Integer Programming.`,

  "dsa-84": `Binary Search follows the Divide and Conquer paradigm by reducing the problem size in each step.

### Steps
1. **Divide**: Check the middle element.
2. **Conquer**: If target is smaller than middle, search left half. If larger, search right half. (Only one subproblem is solved, unlike Merge Sort).
3. **Combine**: No combine step needed as the result is found directly.

### Visual Representation
\`\`\`mermaid
graph TD
    A[Array: 1 to 10] -->|Divide| B[Mid: 5]
    B -->|Conquer| C[Search 1 to 4]
    B -->|Conquer| D[Search 6 to 10]
    style B fill:#fbb
\`\`\`

### Time Complexity
- **O(log N)**`,

  "dsa-85": `Given a set of points in a 2D plane, find the pair of points with the smallest distance between them.

### Divide and Conquer Approach
1. Sort points by X-coordinate.
2. Divide the set into two halves.
3. Recursively find the closest distance in left and right halves (let min be \`d\`).
4. Check if there is a pair with one point in left half and one in right half with distance \`< d\`. This involves looking at a strip of width \`2d\` around the dividing line.

### Visual Representation
\`\`\`mermaid
graph TD
    Points[Set of Points] --> Divide[Divide by X-coord]
    Divide --> Left[Left Half: d_left]
    Divide --> Right[Right Half: d_right]
    Left & Right --> Strip[Check Strip of width 2d]
    style Strip fill:#bfb
\`\`\`

### Time Complexity
- **O(N log N)** using a clever merge step to keep Y-coordinates sorted.`,

  "dsa-86": `This can be solved in logarithmic time using Divide and Conquer.

### Approach
- We want to partition the combined array into two halves such that all elements in the left half are smaller than all elements in the right half.
- We can perform a binary search on the smaller array to find the correct partition point.
- Let partition in array 1 be \`i\` and in array 2 be \`j\`. We need \`L1 <= R2\` and \`L2 <= R1\`.

### Visual Representation
\`\`\`mermaid
graph TD
    subgraph Array 1
    A[1, 3] | B[8, 9]
    end
    subgraph Array 2
    C[2] | D[4, 5, 7]
    end
    style B fill:#fbb
    style C fill:#bfb
\`\`\`

### Time Complexity
- **O(log(min(N, M)))**`,

  "dsa-88": `While Kadane's algorithm is O(N), the Divide and Conquer approach is O(N log N) and is a good exercise in the paradigm.

### Approach
- Divide the array into two halves.
- The maximum subarray sum can be in:
  1. The left half.
  2. The right half.
  3. Crossing the midpoint.
- Find max of these three.

### Visual Representation
\`\`\`mermaid
graph TD
    Arr[Array] --> Left[Left Half Max]
    Arr --> Right[Right Half Max]
    Arr --> Cross[Crossing Midpoint Max]
    Left & Right & Cross --> Max[Max of Three]
    style Max fill:#bfb
\`\`\`

### Crossing Subarray
- Find max sum starting from mid and going left, and max sum starting from mid+1 and going right. Add them.`,

  "dsa-90": `A peak element is an element that is strictly greater than its neighbors. An array may have multiple peak elements, we need to find any one.

### Divide and Conquer Approach
- Use a modified binary search.
- If the middle element is greater than its neighbors, it's a peak.
- If the left neighbor is greater, there must be a peak in the left half.
- If the right neighbor is greater, there must be a peak in the right half.

### Visual Representation
\`\`\`mermaid
graph TD
    Arr[1, 3, 20, 4, 1, 0] --> Mid[Mid: 20]
    Mid -->|20 > 3 and 20 > 4| Peak[Peak Found: 20]
    style Peak fill:#bfb
\`\`\`

### Time Complexity
- **O(log N)**`,

  "dsa-93": `Sudoku is a logic-based, combinatorial number-placement puzzle. Backtracking is a common way to solve it programmatically.

### Approach
- Find an empty location.
- Try placing numbers 1 to 9.
- Check if the number is valid in the current row, column, and 3x3 box.
- If valid, recursively try to fill the rest of the grid.
- If no number leads to a solution, reset the cell and backtrack.

### Visual Representation (Backtracking Tree)
\`\`\`mermaid
graph TD
    Start[Empty Cell] --> Try1[Try 1]
    Start --> Try2[Try 2]
    Try1 -->|Valid| Next[Next Cell]
    Try2 -->|Invalid| Backtrack[Backtrack]
    style Backtrack fill:#faa
\`\`\`

### Time Complexity
- **O(9^(N*N))** in the worst case, but heavily pruned by validity checks.`,

  "dsa-95": `Given a set of non-negative integers and a value \`sum\`, determine if there is a subset of the given set with sum equal to given \`sum\`.

### Approaches
1. **Backtracking**: Try including and excluding each element. Good for small sets or when we need to find all subsets.
2. **Dynamic Programming**: Pseudo-polynomial time \`O(N * sum)\`. Good for large sets with small sum values.

### Visual Representation (State Space Tree)
\`\`\`mermaid
graph TD
    Root[Sum=0] -->|Include 2| Left[Sum=2]
    Root -->|Exclude 2| Right[Sum=0]
    Left -->|Include 3| LeftLeft[Sum=5]
    Left -->|Exclude 3| LeftRight[Sum=2]
\`\`\`

### Backtracking Tree
- At each node, we branch based on whether we include the current element or not.`,

  "dsa-96": `A **Hamiltonian Path** in an undirected graph is a path that visits each vertex exactly once. A **Hamiltonian Cycle** is a Hamiltonian path that is a cycle.

### Approach (Backtracking)
- Start from a vertex.
- Add vertices to the path one by one, checking if they are adjacent to the previous vertex and not already visited.
- If all vertices are included and there is an edge from the last to the first vertex, a cycle is found.

### Visual Representation
\`\`\`mermaid
graph TD
    A((A)) --- B((B))
    B --- C((C))
    C --- D((D))
    D --- A
    
    subgraph Cycle
    A1((A)) --- B1((B))
    B1 --- C1((C))
    C1 --- D1((D))
    D1 --- A1
    end
    
    style A1 fill:#bfb
    style B1 fill:#bfb
    style C1 fill:#bfb
    style D1 fill:#bfb
\`\`\`

### Complexity
- The problem is **NP-complete**.`,

  "dsa-97": `Explain the m-Coloring Problem.

Given an undirected graph and a number \`m\`, determine if the graph can be colored with at most \`m\` colors such that no two adjacent vertices have the same color.

### Approach (Backtracking)
- Try coloring vertices one by one.
- For each vertex, try all available colors (1 to \`m\`).
- Check if the current color assignment is safe (no adjacent vertex has the same color).
- If safe, recurse for the next vertex. If not, try the next color or backtrack.

### Visual Representation
\`\`\`mermaid
graph TD
    A((A: Red)) --- B((B: Blue))
    A --- C((C: Green))
    B --- C
    style A fill:#faa
    style B fill:#bbf
    style C fill:#afa
\`\`\`

### Complexity
- **O(m^V)** where V is the number of vertices.`,

  "dsa-98": `A knight is placed on the first block of an empty board and, moving according to the rules of chess, must visit each square exactly once.

### Approach (Backtracking)
- Try all 8 possible moves for a knight from the current position.
- If a move is valid (within board and not visited), make the move and recurse.
- If all squares are visited, solution found. Else, backtrack.

### Visual Representation
\`\`\`mermaid
graph TD
    Start[Knight at 0,0] --> Move1[Move to 1,2]
    Start --> Move2[Move to 2,1]
    Move1 -->|Recurse| Next[...]
\`\`\`

### Optimization
- **Warnsdorff's Rule**: Move to the square that has the fewest onward moves. This drastically reduces the search space.`,

  "dsa-100": `**Map Coloring** is a specific application of **Graph Coloring**. Any map on a plane can be represented as a graph where regions are vertices and sharing a border means an edge connects them.

### Four Color Theorem
- States that any map in a plane can be colored using at most **four colors** in such a way that regions sharing a common boundary (other than a single point) do not share the same color.
- This translates to saying that every planar graph is 4-colorable.

### Visual Representation
\`\`\`mermaid
graph TD
    subgraph Map to Graph
    RegionA((A)) --- RegionB((B))
    RegionB --- RegionC((C))
    RegionC --- RegionA
    end
    style RegionA fill:#faa
    style RegionB fill:#bbf
    style RegionC fill:#afa
\`\`\`

### Use Cases of Graph Coloring
- Register allocation in compilers.
- Exam scheduling (avoiding conflicts).
- Frequency assignment in mobile networks.`
};

const dsa = data.find(d => d.slug === 'dsa');
if (dsa) {
  dsa.interviewVault.forEach(q => {
    if (dsaAnswers[q.id]) {
      q.answer = dsaAnswers[q.id];
    }
  });
  
  fs.writeFileSync(dataFile, JSON.stringify(data, null, 2));
  console.log('Successfully updated DSA questions with diagrams.');
} else {
  console.error('DSA domain not found.');
}
