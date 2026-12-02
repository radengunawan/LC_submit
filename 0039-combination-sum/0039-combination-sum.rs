impl Solution {
    pub fn combination_sum(nums: Vec<i32>, target: i32) -> Vec<Vec<i32>> {
        let mut res = Vec::new();
        let mut nums = nums;
        nums.sort();

        fn dfs(nums: &[i32], target: i32, i: usize, cur: &mut Vec<i32>, total: i32, res: &mut Vec<Vec<i32>>) {
            if total == target {
                res.push(cur.clone());
                return;
            }
            for j in i..nums.len() {
                if total + nums[j] > target {
                    return;
                }
                cur.push(nums[j]);
                dfs(nums, target, j, cur, total + nums[j], res);
                cur.pop();
            }
        }

        dfs(&nums, target, 0, &mut vec![], 0, &mut res);
        res
    }
}

// Synced seamlessly with LeetHub Pro
// Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
// Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna