package com.example.springboot.controller;

import com.baomidou.mybatisplus.core.metadata.IPage;
import com.example.springboot.common.Result;
import com.example.springboot.entity.Type;
import com.example.springboot.service.ITypeService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@CrossOrigin
@RestController
@RequestMapping("/type")
public class TypeController {

    @Autowired
    private ITypeService typeService;

    @PostMapping("/add")
    public Result add(@RequestBody Type type){
        typeService.save(type);
        return Result.success();
    }

    @PostMapping("/update")
    public Result update(@RequestBody Type type){
        typeService.update(type);
        return Result.success();
    }

    @DeleteMapping("/delete/{id}")  // 使用路径参数
    public Result delete(@PathVariable Integer id){
        typeService.remove(id);
        return Result.success();
    }

    @GetMapping("/selectAll")
    public Result selectAll(){
        return Result.success(typeService.selectAll());
    }

    @GetMapping("/selectById/{id}")
    public Result selectById(@PathVariable Integer id){
        return Result.success(typeService.selectById(id));
    }

    @GetMapping("/selectPage")
    public Result selectPage(@RequestParam(defaultValue = "") String name,
                             @RequestParam Integer pageNum,
                             @RequestParam Integer pageSize){
        IPage<Type> page = typeService.selectPage(pageNum, pageSize, name);
        return Result.success(page);
    }
}
