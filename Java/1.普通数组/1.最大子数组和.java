/*
Author: SanctusDei
Email: jiahaog006@gmail.com
Homepage: https://github.com/SanctusDei

Problem: 最大子数和
Link:
Tags:
Approach:
Time Complexity: O()
Space Complexity: O()
*/

import java.util.*;

class Solution {

  public int maxSubArray(int[] nums) {

    int dp = nums[0];

    int ans = nums[0];

    for (int i = 1; i < nums.length; i++) {

      dp = Math.max(nums[i], dp + nums[i]);
      ans = Math.max(ans, dp);
    }

    return ans;
  }

  public void solve() {

    int[] nums = new int[] {-2, 1, -3, 4, -1, 2, 1, -5, 4};
    System.out.println(maxSubArray(nums));

    int[] nums2 = new int[] {1};
    System.out.println(maxSubArray(nums2));

    int[] nums3 = new int[] {5, 4, -1, 7, 8};
    System.out.println(maxSubArray(nums3));
  }

  public static void main(String[] args) {
    Solution solution = new Solution();
    solution.solve();
  }
}
